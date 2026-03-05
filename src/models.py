"""
Shared Pydantic data models for the Recruiter Finder pipeline.

JobRow       — one row from the xlsx (produced by data_loader)
SearchResult — top-3 URLs the router found (produced by search_router)
Lead         — final contact extracted by the agent (produced by agent)
CompanyRecord — one unique company aggregated across all its job rows (pipeline)
OutputRow    — one row in the final results CSV
"""

from __future__ import annotations

from typing import Any, Optional
from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Remote / data_loader models
# ---------------------------------------------------------------------------

class JobRow(BaseModel):
    """One normalized row from the source xlsx."""
    company_name_raw: str           # Original Japanese name, e.g. "PayPay証券株式会社"
    company_name_clean: str         # Cleaned, e.g. "PayPay証券"
    company_url: str                # Base URL, e.g. "https://www.paypay-sec.co.jp"
    phone: Optional[str] = None
    postal_code: Optional[str] = None
    address: Optional[str] = None
    position: str                   # Job role, e.g. "Product Designer"
    job_posting_url: Optional[str] = None   # Original job listing URL
    notes: Optional[str] = None


class SearchResult(BaseModel):
    """Pre-search output: the top-3 URLs to pass to the agent."""
    job_row: JobRow
    wantedly_url: Optional[str] = None     # Found via DuckDuckGo search
    linkedin_url: str = ""                 # Always constructed from company name
    recruit_url: Optional[str] = None      # company base URL + /recruit
    top_urls: list[str] = Field(default_factory=list)  # Final ordered list (max 3)


# ---------------------------------------------------------------------------
# Agent output
# ---------------------------------------------------------------------------

class Lead(BaseModel):
    """Structured output from the browser-use agent for one company."""
    target_name: str = ""
    target_title: str = ""
    source_url: str = ""
    confidence_score: int = Field(default=0, ge=0, le=10)
    # Contact details
    email: str = ""                  # email address found on page (empty = not found)
    email_on_page: bool = False      # True = found directly on page; False = guessed
    phone: str = ""                  # phone/mobile found on recruiter profile
    linkedin_url: str = ""           # verified LinkedIn profile URL
    linkedin_verified: bool = False  # True = profile confirmed to match name+company


# ---------------------------------------------------------------------------
# Pipeline / per-company models
# ---------------------------------------------------------------------------

class CompanyRecord(BaseModel):
    """Represents one unique company aggregated from all matching Excel rows."""
    name_jp: str
    name_en: str = ""
    homepage_url: str = ""
    domain: str = ""
    phone: str = ""
    postal_code: str = ""
    address: str = ""
    job_rows: list[dict[str, Any]] = Field(default_factory=list)


class OutputRow(BaseModel):
    """One row in the final results CSV — merges CompanyRecord + Lead + job fields."""
    # Company
    company_name: str           # Japanese full name
    company_homepage: str
    # Job
    job_title: str
    job_url: str
    # Contact / Lead
    contact_name: str
    contact_title: str
    contact_email: str          # email address (from page or guessed permutation)
    email_source: str           # "found_on_page" | "guessed" | ""
    contact_phone: str          # phone/mobile found on their profile
    contact_linkedin: str       # verified LinkedIn profile URL
    linkedin_verified: str      # "yes" | "unverified" | ""
    confidence_score: int
    contact_source_url: str
