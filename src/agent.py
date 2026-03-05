"""Role 2: Browser-use + Gemini agent + email guesser."""

from __future__ import annotations

import asyncio
import json
import logging
import os
import random
import re
from typing import Any

from .models import CompanyRecord, Lead
from .prompts import RECRUITER_AGENT_PROMPT

logger = logging.getLogger(__name__)

# Realistic desktop user-agents to rotate through
_USER_AGENTS = [
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_3_1) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.3.1 Safari/605.1.15",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:123.0) Gecko/20100101 Firefox/123.0",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
]


def guess_emails(name: str, domain: str) -> list[str]:
    """Generate standard email permutations for a given name and domain.

    Returns empty list for non-ASCII (Japanese) names — they produce invalid addresses.
    """
    if not name or not domain:
        return []

    if not name.isascii():
        return []

    domain = domain.strip().lower().lstrip("www.").strip("/")
    parts = name.strip().split()

    if len(parts) < 2:
        return [f"{parts[0].lower()}@{domain}"]

    first = parts[0].lower()
    last = parts[-1].lower()
    f = first[0]

    permutations = [
        f"{first}@{domain}",
        f"{last}@{domain}",
        f"{f}.{last}@{domain}",
        f"{first}.{last}@{domain}",
        f"{f}{last}@{domain}",
        f"{f}_{last}@{domain}",
    ]

    seen: set[str] = set()
    result: list[str] = []
    for email in permutations:
        if email not in seen:
            seen.add(email)
            result.append(email)
    return result


def _extract_json(raw: str) -> dict[str, Any] | None:
    """Extract the first JSON object from a potentially verbose agent response."""
    if not raw:
        return None

    try:
        return json.loads(raw.strip())
    except json.JSONDecodeError:
        pass

    fence_match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", raw, re.DOTALL)
    if fence_match:
        try:
            return json.loads(fence_match.group(1))
        except json.JSONDecodeError:
            pass

    brace_match = re.search(r"\{.*\}", raw, re.DOTALL)
    if brace_match:
        try:
            return json.loads(brace_match.group(0))
        except json.JSONDecodeError:
            pass

    return None


class RecruiterAgent:
    """Wraps browser-use Agent (v0.12+) with Gemini 2.0 Flash."""

    def __init__(self, headless: bool = False) -> None:
        from browser_use.llm.google import ChatGoogle

        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise EnvironmentError("GOOGLE_API_KEY environment variable is not set.")

        self.llm = ChatGoogle(model="gemini-2.0-flash", api_key=api_key)
        self.headless = headless
        self._api_key = api_key

    async def _knowledge_precheck(
        self, company: CompanyRecord, job_title: str = ""
    ) -> str:
        """Ask Gemini to recall known HR/TA contacts for this company from training data.

        Returns a short text hint (or empty string if nothing known).
        """
        prompt = (
            f"Based on your training knowledge, do you know any specific HR managers, "
            f"Talent Acquisition specialists, or recruiters at {company.name_jp} "
            f"({company.name_en or company.domain}) in Japan? "
            f"The role being hired is: {job_title or 'general'}.\n\n"
            f"If you know specific names with reasonable confidence, list them with "
            f"their titles in 1-3 sentences. "
            f"If you have no reliable information, respond with exactly: "
            f"'No known contacts in training data.'"
        )
        try:
            from google import genai

            client = genai.Client(api_key=self._api_key)
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(
                None,
                lambda: client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=prompt,
                ),
            )
            result = (response.text or "").strip()
            if "no known contacts" in result.lower():
                logger.info("Knowledge precheck for %s: nothing known", company.name_jp)
                return ""
            logger.info(
                "Knowledge precheck for %s: %s", company.name_jp, result[:200]
            )
            return result
        except Exception as exc:
            logger.warning(
                "Knowledge precheck failed for %s: %s", company.name_jp, exc
            )
            return ""

    async def find_recruiter(
        self,
        company: CompanyRecord,
        candidate_urls: list[str],
        job_title: str = "",
    ) -> Lead | None:
        """Run the browser agent for one company+job and return a Lead (or None on failure)."""
        from browser_use import Agent, BrowserProfile

        # Step 0: ask Gemini what it already knows about this company's HR team
        knowledge_hint = await self._knowledge_precheck(company, job_title)
        knowledge_section = ""
        if knowledge_hint:
            knowledge_section = (
                f"\nKnowledge seed (from model training data — verify before trusting):\n"
                f"{knowledge_hint}\n"
            )

        url_list = "\n".join(f"- {u}" for u in candidate_urls if u)

        task = f"""Find the recruiter or hiring contact responsible for this role and collect
their full contact details (name, title, email, phone, LinkedIn URL).

Company: {company.name_jp} ({company.name_en or 'n/a'})
Homepage: {company.homepage_url}
Domain: {company.domain}
Job Title: {job_title or 'n/a'}
{knowledge_section}
Start with the company's official career/recruit page, then use Google/Bing search
to find contacts via search snippets. Do NOT navigate directly to Doda, R-Agent,
or similar portals — they block bots. Extract LinkedIn profile info from Google
search snippets rather than browsing LinkedIn directly.

Suggested starting URLs:
{url_list}

Return ONLY a JSON object in this exact format (no extra text):
{{
  "target_name": "<full name or empty string>",
  "target_title": "<their HR/recruiting title or empty string>",
  "source_url": "<URL or search snippet source where you found this person>",
  "confidence_score": <integer 0-10>,
  "email": "<email address if found on an accessible page, or empty string>",
  "email_on_page": <true if you saw the email directly on a page>,
  "phone": "<phone or mobile if found on their profile, or empty string>",
  "linkedin_url": "<full linkedin.com/in/... URL from search snippet, or empty string>",
  "linkedin_verified": <true if snippet confirms both name AND company match>
}}
"""

        # Rotate user-agent each run to reduce fingerprinting
        user_agent = random.choice(_USER_AGENTS)

        # Note: browser_use's 8s page-readiness timeout is hardcoded in session.py
        # and not configurable via BrowserProfile. With the Information-First strategy
        # (career pages + search snippets rather than slow portals) this is acceptable.
        browser_profile = BrowserProfile(
            headless=self.headless,
            user_agent=user_agent,
        )

        agent = Agent(
            task=task,
            llm=self.llm,
            browser_profile=browser_profile,
            extend_system_message=RECRUITER_AGENT_PROMPT,
            max_failures=5,
        )

        try:
            history = await agent.run(max_steps=60)
            raw_output = history.final_result() or ""
            logger.debug("Raw agent output for %s: %.500s", company.name_jp, raw_output)

            lead = self._parse_agent_output(raw_output, company)

            # Fallback: use LLM to convert accumulated agent memory into structured JSON
            if lead is None:
                lead = await self._extract_lead_from_history(history, company)

            return lead
        except Exception as exc:
            logger.error("Agent failed for %s: %s", company.name_jp, exc)
            return None

    async def _extract_lead_from_history(
        self, history, company: CompanyRecord
    ) -> Lead | None:
        """After agent run, use LLM to convert accumulated memory/notes to JSON Lead."""
        memories: list[str] = []
        if hasattr(history, "model_thoughts"):
            thoughts = history.model_thoughts()
            for brain in thoughts[-5:]:
                if brain.memory and brain.memory not in memories:
                    memories.append(brain.memory)

        extracted: list[str] = []
        if hasattr(history, "extracted_content"):
            extracted = [c for c in history.extracted_content() if c]

        if not memories and not extracted:
            logger.warning("No memory or extracted content for %s", company.name_jp)
            return None

        context = "\n\n---\n\n".join(memories[-3:] + extracted[-3:])
        logger.info(
            "LLM fallback: converting %d memory + %d extracted items for %s",
            len(memories),
            len(extracted),
            company.name_jp,
        )

        prompt = f"""You are extracting recruiter contact information from research notes.

Company: {company.name_jp} ({company.name_en or 'n/a'})
Domain: {company.domain}

Research notes collected by a browser agent:
{context[:4000]}

Based ONLY on the information above, output a JSON object in this EXACT format:
{{
  "target_name": "<full name of recruiter/HR person, or empty string if not found>",
  "target_title": "<their job title, or empty string>",
  "source_url": "<URL where they were found, or empty string>",
  "confidence_score": <integer 0-10 based on how confident you are>,
  "email": "<email address if explicitly mentioned in the notes, or empty string>",
  "email_on_page": <true if email was explicitly found on a page, false otherwise>,
  "phone": "<phone number if explicitly mentioned, or empty string>",
  "linkedin_url": "<full linkedin.com/in/... URL if mentioned, or empty string>",
  "linkedin_verified": <true if notes confirm name AND company match on LinkedIn, false otherwise>
}}

Output ONLY the JSON object, no other text."""

        try:
            from google import genai

            client = genai.Client(api_key=self._api_key)
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(
                None,
                lambda: client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=prompt,
                ),
            )
            raw = response.text or ""
            logger.debug("LLM fallback output for %s: %.500s", company.name_jp, raw)
            return self._parse_agent_output(raw, company)
        except Exception as exc:
            logger.warning("LLM fallback failed for %s: %s", company.name_jp, exc)
            return None

    def _parse_agent_output(
        self, raw: str, company: CompanyRecord, *, warn: bool = True
    ) -> Lead | None:
        """Parse JSON from agent output into a Lead model."""
        data = _extract_json(raw)
        if data is None:
            if warn:
                logger.warning(
                    "Could not extract JSON from agent output for %s", company.name_jp
                )
            return None

        for bool_field in ("email_on_page", "linkedin_verified"):
            val = data.get(bool_field)
            if isinstance(val, str):
                data[bool_field] = val.lower() in ("true", "yes", "1")

        try:
            lead = Lead(**data)
        except Exception as exc:
            logger.warning("Lead validation failed for %s: %s", company.name_jp, exc)
            return None

        # If no email found on page but we have an ASCII name, generate a guess
        if not lead.email and lead.target_name and company.domain:
            guesses = guess_emails(lead.target_name, company.domain)
            if guesses:
                lead.email = guesses[0]
                lead.email_on_page = False
                logger.info("Email guess for %s: %s", lead.target_name, lead.email)

        return lead
