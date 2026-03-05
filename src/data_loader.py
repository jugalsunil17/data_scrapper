"""
Step 1 — Data Ingestion & Normalization

Loads the source xlsx file, cleans company names (strips Japanese corporate
suffixes like 株式会社), extracts base URLs, and returns a list of JobRow objects.
"""

import re
from pathlib import Path
from urllib.parse import urlparse

import openpyxl

from .models import JobRow

# ---------------------------------------------------------------------------
# Japanese corporate suffixes to strip for cleaner search queries
# ---------------------------------------------------------------------------
_JP_SUFFIXES = [
    "株式会社",
    "合同会社",
    "有限会社",
    "合資会社",
    "合名会社",
    "一般社団法人",
    "公益社団法人",
    "一般財団法人",
    "公益財団法人",
    "社会福祉法人",
    "学校法人",
    "NPO法人",
    "特定非営利活動法人",
]

# Regex: strip any leading/trailing whitespace + Japanese middle-dot (・)
_CLEANUP_RE = re.compile(r"^[\s・]+|[\s・]+$")


def normalize_company_name(name: str) -> str:
    """
    Remove Japanese corporate suffixes so the name can be used cleanly in
    search queries and email-pattern guessing.

    Examples:
        "PayPay証券株式会社"  -> "PayPay証券"
        "株式会社サイバーエージェント" -> "サイバーエージェント"
    """
    cleaned = name.strip()
    for suffix in _JP_SUFFIXES:
        cleaned = cleaned.replace(suffix, "")
    return _CLEANUP_RE.sub("", cleaned)


def extract_base_url(url: str) -> str:
    """
    Return only scheme + netloc from a URL.

    Examples:
        "https://www.paypay-sec.co.jp/jobs/123" -> "https://www.paypay-sec.co.jp"
        "" -> ""
    """
    if not url:
        return ""
    try:
        parsed = urlparse(url.strip())
        if parsed.scheme and parsed.netloc:
            return f"{parsed.scheme}://{parsed.netloc}"
    except Exception:
        pass
    return url.strip()


def load_job_rows(file_path: str | Path) -> list[JobRow]:
    """
    Load all data rows from the xlsx, normalize names and URLs,
    and return a list of JobRow objects ready for the pipeline.

    Skips rows where either company name or position is missing.
    """
    wb = openpyxl.load_workbook(str(file_path), data_only=True)
    ws = wb.active

    rows: list[JobRow] = []

    # Expected column order (row 1 is header, data starts at row 2):
    # 企業名, 企業HP URL, 電話番号, 郵便番号, 住所, 募集職種, 募集職種URL, 備考
    for raw_row in ws.iter_rows(min_row=2, values_only=True):
        (
            company_raw,
            company_url_raw,
            phone_raw,
            postal_raw,
            address_raw,
            position_raw,
            job_url_raw,
            notes_raw,
        ) = (list(raw_row) + [None] * 8)[:8]  # pad short rows

        # Skip incomplete rows
        if not company_raw or not position_raw:
            continue

        company_raw = str(company_raw).strip()
        position = str(position_raw).strip()

        rows.append(
            JobRow(
                company_name_raw=company_raw,
                company_name_clean=normalize_company_name(company_raw),
                company_url=extract_base_url(str(company_url_raw) if company_url_raw else ""),
                phone=str(phone_raw).strip() if phone_raw else None,
                postal_code=str(postal_raw).strip() if postal_raw else None,
                address=str(address_raw).strip() if address_raw else None,
                position=position,
                job_posting_url=str(job_url_raw).strip() if job_url_raw else None,
                notes=str(notes_raw).strip() if notes_raw else None,
            )
        )

    wb.close()
    return rows
