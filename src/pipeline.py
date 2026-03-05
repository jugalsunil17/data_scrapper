"""Role 1: Load, normalize, dedup, pre-search, concurrency, and export."""

from __future__ import annotations

import asyncio
import csv
import logging
import os
import random
import re
import time
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd

from .models import CompanyRecord, Lead, OutputRow

logger = logging.getLogger(__name__)

# Legal suffixes to strip from Japanese company names for cleaner search queries
_LEGAL_SUFFIXES = [
    "株式会社",
    "合同会社",
    "有限会社",
    "一般社団法人",
    "一般財団法人",
    "公益社団法人",
    "公益財団法人",
    "特定非営利活動法人",
    "NPO法人",
]


def _normalize_company_name(name: str) -> str:
    """Strip legal suffixes and whitespace from a Japanese company name."""
    name = name.strip()
    for suffix in _LEGAL_SUFFIXES:
        name = name.replace(suffix, "")
    return name.strip()


def _extract_domain(url: str) -> str:
    """Extract bare domain (without www.) from a URL string."""
    if not url or not isinstance(url, str):
        return ""
    url = url.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower()
        if domain.startswith("www."):
            domain = domain[4:]
        return domain
    except Exception:
        return ""


def load_and_normalize(xlsx_path: str) -> list[CompanyRecord]:
    """Read Excel file and return one CompanyRecord per unique company (58 total)."""
    df = pd.read_excel(xlsx_path)

    # Rename columns to stable internal names
    col_map = {
        "企業名（日本語正式名称）": "name_jp",
        "企業HP URL": "homepage_url",
        "電話番号（代表番号）": "phone",
        "郵便番号": "postal_code",
        "住所": "address",
        "募集職種": "job_title",
        "募集職種ＵＲＬ": "job_url",
        "備考": "remarks",
    }
    df = df.rename(columns=col_map)

    # Coerce all columns to strings (handle NaN)
    for col in df.columns:
        df[col] = df[col].fillna("").astype(str).str.strip()

    companies: dict[str, CompanyRecord] = {}

    for _, row in df.iterrows():
        raw_name = row.get("name_jp", "")
        if not raw_name:
            continue

        # Use normalized name as grouping key
        key = _normalize_company_name(raw_name)
        if not key:
            key = raw_name

        if key not in companies:
            homepage = row.get("homepage_url", "")
            companies[key] = CompanyRecord(
                name_jp=raw_name,
                name_en=key,  # Will remain as normalized JP name unless overridden
                homepage_url=homepage,
                domain=_extract_domain(homepage),
                phone=row.get("phone", ""),
                postal_code=row.get("postal_code", ""),
                address=row.get("address", ""),
                job_rows=[],
            )

        companies[key].job_rows.append({
            "job_title": row.get("job_title", ""),
            "job_url": row.get("job_url", ""),
            "remarks": row.get("remarks", ""),
        })

    result = list(companies.values())
    logger.info("Loaded %d unique companies from %d rows", len(result), len(df))
    return result


def _career_page_candidates(company: CompanyRecord) -> list[str]:
    """Derive likely career/recruit page URLs from the company's homepage."""
    if not company.homepage_url:
        return []
    base = company.homepage_url.rstrip("/")
    return [
        f"{base}/careers",
        f"{base}/recruit",
        f"{base}/採用",
        f"{base}/jobs",
        f"{base}/en/careers",
        f"{base}/company/careers",
    ]


def pre_search(company: CompanyRecord, job_title: str = "") -> list[str]:
    """Return candidate URLs for the agent: career pages first, then search results.

    Strategy (Information-First):
    1. Derive career-page URLs directly from the company's domain (always accessible).
    2. Run broad DuckDuckGo searches for recruiter names via search snippets.
    3. Avoid portal-specific queries that lead to bot-blocking sites.
    """
    name = company.name_en or company.name_jp
    domain = company.domain

    # Seed with company's own career pages — these are always highest priority
    career_urls = _career_page_candidates(company)

    # Broad search queries — agent reads snippets, doesn't need to click through
    queries: list[str] = []
    if job_title:
        queries += [
            f'"{name}" "{job_title}" 採用担当 OR recruiter OR "HR Manager"',
            f'"{name}" "{job_title}" recruiter site:linkedin.com/in',
        ]
    queries += [
        f"{name} wantedly 採用",
        f'"{name}" HR contact OR careers email OR 人事 担当者',
        f"{name} recruiter site:linkedin.com/in" if not job_title else "",
    ]
    queries = [q for q in queries if q]  # drop empty strings

    search_urls: list[str] = []
    seen: set[str] = set(career_urls)  # don't re-add career pages

    try:
        from ddgs import DDGS
        ddgs = DDGS()
        for query in queries:
            if len(search_urls) >= 4:
                break
            try:
                results = ddgs.text(query, max_results=5, region="jp-jp")
                for r in results:
                    url = r.get("href", "")
                    # Skip portal sites that block bots — agent will use search snippets
                    if any(
                        blocked in url
                        for blocked in ("doda.jp", "r-agent.com", "daijob.com", "rikunabi.com")
                    ):
                        continue
                    if url and url not in seen:
                        seen.add(url)
                        search_urls.append(url)
                        if len(search_urls) >= 4:
                            break
            except Exception as exc:
                logger.warning("DuckDuckGo query failed ('%s'): %s", query, exc)
    except Exception as exc:
        logger.error("DuckDuckGo search failed for %s: %s", company.name_jp, exc)

    # Career pages lead the list so the agent checks them first
    combined = career_urls + search_urls
    logger.info(
        "Pre-search for %s [%s] → %d URLs (%d career + %d search): %s",
        company.name_jp,
        job_title or "—",
        len(combined),
        len(career_urls),
        len(search_urls),
        combined,
    )
    return combined


_NA = "Nothing available."


def _na(val: str) -> str:
    """Return the value if non-empty, otherwise the standard not-found sentinel."""
    return val if val and val.strip() else _NA


def _build_output_row(
    company: CompanyRecord,
    job: dict,
    lead: Lead | None,
) -> OutputRow:
    """Build one OutputRow from a single job entry and its Lead result."""
    lead = lead or Lead()

    if lead.email and lead.email_on_page:
        email_source = "found_on_page"
    elif lead.email:
        email_source = "guessed"
    else:
        email_source = _NA

    linkedin_verified = (
        "yes" if lead.linkedin_verified else ("unverified" if lead.linkedin_url else _NA)
    )

    return OutputRow(
        company_name=company.name_jp,
        company_homepage=company.homepage_url,
        job_title=job.get("job_title", ""),
        job_url=job.get("job_url", ""),
        contact_name=_na(lead.target_name),
        contact_title=_na(lead.target_title),
        contact_email=_na(lead.email),
        email_source=email_source,
        contact_phone=_na(lead.phone),
        contact_linkedin=_na(lead.linkedin_url),
        linkedin_verified=linkedin_verified,
        confidence_score=lead.confidence_score,
        contact_source_url=_na(lead.source_url),
    )


def _append_rows_to_csv(rows: list[OutputRow], path: str, write_header: bool) -> None:
    """Append output rows to CSV, writing header only on first call."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    mode = "w" if write_header else "a"
    # utf-8-sig = UTF-8 with BOM so Excel opens Japanese characters correctly
    with open(path, mode, newline="", encoding="utf-8-sig") as f:
        fieldnames = list(OutputRow.model_fields.keys())
        writer = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)
        if write_header:
            writer.writeheader()
        for row in rows:
            data = {k: (v if v is not None else "") for k, v in row.model_dump().items()}
            writer.writerow(data)


async def _process_company(
    company: CompanyRecord,
    agent,
    output_path: str,
    csv_lock: asyncio.Lock,
    is_first: asyncio.Event,
    dry_run: bool = False,
) -> list[OutputRow]:
    """Process one company: run one agent per job row (Deep Search Mode).

    Each job title gets its own pre-search + agent run so that different
    departments / recruiters are discovered independently.
    """
    start = time.monotonic()
    logger.info("START %s (%d job rows)", company.name_jp, len(company.job_rows))

    output_rows: list[OutputRow] = []

    for job_idx, job in enumerate(company.job_rows):
        job_title = job.get("job_title", "")
        job_url = job.get("job_url", "")

        logger.info(
            "  Job %d/%d — %s | %s",
            job_idx + 1, len(company.job_rows), job_title, company.name_jp,
        )

        # Build job-url-first candidate URL list
        candidate_urls = []
        if job_url:
            candidate_urls.append(job_url)
        for url in pre_search(company, job_title=job_title):
            if url not in candidate_urls:
                candidate_urls.append(url)

        lead: Lead | None = None
        if not dry_run:
            for attempt in range(1, 4):  # Up to 3 attempts per job row
                try:
                    lead = await agent.find_recruiter(
                        company, candidate_urls, job_title=job_title
                    )
                    break
                except Exception as exc:
                    logger.warning(
                        "Attempt %d failed for %s [%s]: %s",
                        attempt, company.name_jp, job_title, exc,
                    )
                    if attempt < 3:
                        await asyncio.sleep(10)

        row = _build_output_row(company, job, lead)
        output_rows.append(row)

        # Write this row immediately so we don't lose data on crash
        async with csv_lock:
            write_header = not is_first.is_set()
            _append_rows_to_csv([row], output_path, write_header)
            if write_header:
                is_first.set()

        logger.info(
            "  Job done — %s [%s] → %s (confidence=%d)",
            company.name_jp, job_title,
            lead.target_name if lead else "None",
            lead.confidence_score if lead else 0,
        )

        # Stagger between jobs within the same company to avoid rate limits
        if job_idx < len(company.job_rows) - 1:
            delay = random.uniform(10, 25)
            logger.info("  Waiting %.1fs before next job row…", delay)
            await asyncio.sleep(delay)

    duration = time.monotonic() - start
    logger.info(
        "DONE %s in %.1fs — %d job rows processed",
        company.name_jp, duration, len(output_rows),
    )
    return output_rows


async def run_pipeline(
    xlsx_path: str,
    output_path: str,
    concurrency: int = 3,
    headless: bool = False,
    dry_run: bool = False,
    limit: int | None = None,
    resume: bool = False,
) -> None:
    """Main async orchestrator for the full pipeline."""
    companies = load_and_normalize(xlsx_path)
    if limit:
        companies = companies[:limit]
        logger.info("Limiting run to first %d companies", limit)

    if resume and Path(output_path).exists():
        done_df = pd.read_csv(output_path)
        done_companies = set(done_df["company_name"].dropna().unique())
        before = len(companies)
        companies = [c for c in companies if c.name_jp not in done_companies]
        logger.info(
            "Resume mode: skipping %d already-done companies, %d remaining",
            before - len(companies),
            len(companies),
        )

    agent = None
    if not dry_run:
        from .agent import RecruiterAgent
        agent = RecruiterAgent(headless=headless)

    semaphore = asyncio.Semaphore(concurrency)
    csv_lock = asyncio.Lock()
    is_first = asyncio.Event()
    # In resume mode the CSV already exists — mark header as written so we append
    if resume and Path(output_path).exists():
        is_first.set()

    async def run_with_semaphore(company: CompanyRecord, idx: int) -> list[OutputRow]:
        async with semaphore:
            # Stagger starts to avoid hammering search engines
            if idx > 0:
                delay = random.uniform(15, 45)
                logger.info("Waiting %.1fs before processing %s", delay, company.name_jp)
                await asyncio.sleep(delay)
            return await _process_company(
                company, agent, output_path, csv_lock, is_first, dry_run=dry_run
            )

    tasks = [run_with_semaphore(c, i) for i, c in enumerate(companies)]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    total_rows = 0
    for r in results:
        if isinstance(r, list):
            total_rows += len(r)
        elif isinstance(r, Exception):
            logger.error("Company task raised: %s", r)

    logger.info("Pipeline complete. %d output rows written to %s", total_rows, output_path)


def export_csv(rows: list[OutputRow], path: str) -> None:
    """Write a list of OutputRow objects to CSV via pandas (one-shot)."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    data = [{k: (v if v is not None else "") for k, v in row.model_dump().items()} for row in rows]
    df = pd.DataFrame(data)
    # utf-8-sig = BOM for Excel; quoting=QUOTE_ALL prevents NaN on re-read
    df.to_csv(path, index=False, encoding="utf-8-sig", quoting=csv.QUOTE_ALL)
    logger.info("Exported %d rows to %s", len(df), path)
