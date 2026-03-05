"""
Step 2 — Search & Routing

Takes a JobRow and returns a SearchResult with the top-3 targeted URLs to pass
to Role 2's agent. Uses DuckDuckGo to find the real Wantedly page; constructs
the LinkedIn and company /recruit URLs deterministically.
"""

import logging
import time
import random
from urllib.parse import quote_plus

try:
    from ddgs import DDGS  # new package name (pip install ddgs)
except ImportError:
    from duckduckgo_search import DDGS  # fallback for older installs

from .models import JobRow, SearchResult

logger = logging.getLogger(__name__)

# Small delay between DuckDuckGo calls to avoid rate-limiting at the search stage
_DDG_MIN_DELAY = 2.0   # seconds
_DDG_MAX_DELAY = 6.0   # seconds


# ---------------------------------------------------------------------------
# URL builders (deterministic — no network call needed)
# ---------------------------------------------------------------------------

def _build_linkedin_url(company_name_clean: str) -> str:
    """
    Construct a LinkedIn people-search URL for HR/recruiters at this company.
    No login required to view the URL; the agent will handle any walls.
    """
    query = f"{company_name_clean} 採用 recruiter HR"
    return (
        "https://www.linkedin.com/search/results/people/"
        f"?keywords={quote_plus(query)}&origin=GLOBAL_SEARCH_HEADER"
    )


def _build_recruit_url(base_url: str) -> str | None:
    """
    Append /recruit to the company's base URL (most Japanese companies use this
    path for their careers page).
    """
    if not base_url:
        return None
    return base_url.rstrip("/") + "/recruit"


# ---------------------------------------------------------------------------
# DuckDuckGo helpers
# ---------------------------------------------------------------------------

def _ddg_search(query: str, max_results: int = 5) -> list[dict]:
    """
    Run a DuckDuckGo text search and return raw result dicts.
    Returns an empty list on any error (rate-limit, network, etc.).
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        return results
    except Exception as exc:
        logger.warning("DuckDuckGo search failed (query=%r): %s", query, exc)
        return []


def _find_wantedly_url(company_name_clean: str, position: str) -> str | None:
    """
    Search DuckDuckGo for the company's Wantedly page for this position.
    Returns the first result URL that contains 'wantedly.com', or None.
    """
    query = f"{company_name_clean} {position} site:wantedly.com"
    results = _ddg_search(query, max_results=5)

    for r in results:
        href = r.get("href", "")
        if "wantedly.com" in href:
            logger.debug("Wantedly hit: %s", href)
            return href

    logger.debug("No Wantedly page found for: %s | %s", company_name_clean, position)
    return None


def _find_extra_urls(
    company_name_clean: str,
    position: str,
    exclude: set[str],
    needed: int,
) -> list[str]:
    """
    Fallback: run a broader search and return up to `needed` URLs
    not already in `exclude`.
    """
    if needed <= 0:
        return []

    query = f"{company_name_clean} {position} 採用担当 recruiter HR contact"
    results = _ddg_search(query, max_results=10)

    extras: list[str] = []
    for r in results:
        href = r.get("href", "")
        if href and href not in exclude:
            extras.append(href)
            exclude.add(href)
            if len(extras) >= needed:
                break

    return extras


# ---------------------------------------------------------------------------
# Main public function
# ---------------------------------------------------------------------------

def get_search_result(job_row: JobRow) -> SearchResult:
    """
    Build the SearchResult for one JobRow:
      1. Search DuckDuckGo for a Wantedly page.
      2. Construct a LinkedIn search URL.
      3. Construct the company /recruit URL.
      4. Fill any remaining slots (up to 3 total) with a broader search.

    A small random delay is applied after the DuckDuckGo call to avoid
    triggering rate-limits during the search phase.
    """
    company = job_row.company_name_clean
    position = job_row.position

    logger.info("  [router] Searching: %s | %s", company, position)

    # --- 1. Wantedly (DuckDuckGo search) ---
    wantedly_url = _find_wantedly_url(company, position)
    time.sleep(random.uniform(_DDG_MIN_DELAY, _DDG_MAX_DELAY))

    # --- 2. LinkedIn (deterministic) ---
    linkedin_url = _build_linkedin_url(company)

    # --- 3. Company /recruit page (deterministic) ---
    recruit_url = _build_recruit_url(job_row.company_url)

    # --- Assemble top-3 list ---
    seen: set[str] = set()
    top_urls: list[str] = []

    for url in [wantedly_url, linkedin_url, recruit_url]:
        if url and url not in seen:
            top_urls.append(url)
            seen.add(url)

    # --- 4. Fallback: fill remaining slots via broader search ---
    if len(top_urls) < 3:
        extras = _find_extra_urls(company, position, seen, needed=3 - len(top_urls))
        top_urls.extend(extras)
        if extras:
            time.sleep(random.uniform(_DDG_MIN_DELAY, _DDG_MAX_DELAY))

    logger.info("  [router] Top URLs: %s", top_urls)

    return SearchResult(
        job_row=job_row,
        wantedly_url=wantedly_url,
        linkedin_url=linkedin_url,
        recruit_url=recruit_url,
        top_urls=top_urls[:3],
    )
