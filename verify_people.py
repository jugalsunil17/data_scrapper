import asyncio
import json
import logging
import os
import random
import re
from typing import Any

from dotenv import load_dotenv
from src.models import CompanyRecord, Lead
from src.agent import RecruiterAgent, _USER_AGENTS, _extract_json

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class VerificationAgent(RecruiterAgent):
    async def verify_person(
        self, company_name: str, person_name: str, job_title: str = "Recruiter/HR"
    ) -> dict[str, Any]:
        from browser_use import Agent, BrowserProfile

        task = f"""
        Task: verify if {person_name} still works at {company_name} in an HR or Recruitment role.
        
        1. Search for "{person_name} {company_name}" on Google/LinkedIn.
        2. Check their current LinkedIn profile or company page to see if they are still employed there in an HR capacity.
        3. If they are CONFIRMED to be still working there in HR/Recruitment:
           - Return their details with status "Verified".
        4. If they have LEFT the company, or changed roles to non-HR (e.g. Engineer), or if you cannot find them at all:
           - You MUST find a NEW recruiter or HR manager for {company_name}.
           - Return the NEW person's details with status "Left" or "Not Found" or "Not HR" and the new person's name/URL.
        
        Output JSON format:
        {{
            "original_person": "{person_name}",
            "status": "Verified" | "Left" | "Not Found" | "Not HR",
            "new_person_name": "<New Name if status is not Verified, else empty>",
            "new_person_url": "<New LinkedIn URL if status is not Verified, else empty>",
            "reason": "<Brief explanation, e.g. 'Moved to Company X' or 'Now an Engineer'>",
            "verified_linkedin_url": "<URL of the original person if found>"
        }}
        """

        user_agent = random.choice(_USER_AGENTS)
        browser_profile = BrowserProfile(
            headless=self.headless,
            user_agent=user_agent,
        )

        agent = Agent(
            task=task,
            llm=self.llm,
            browser_profile=browser_profile,
        )

        try:
            history = await agent.run(max_steps=20)
            raw_output = history.final_result() or ""
            logger.info(f"Raw output for {company_name}: {raw_output}")

            result = _extract_json(raw_output)
            return result
        except Exception as exc:
            logger.error(f"Verification failed for {company_name}: {exc}")
            return None


async def main():
    load_dotenv()
    if not os.getenv("GOOGLE_API_KEY"):
        print("GOOGLE_API_KEY not set")
        return

    agent = VerificationAgent(headless=True)

    targets = [
        {"company": "Mico (株式会社Mico / MICO WORLD)", "people": ["Fukuda Masayuki"]}
    ]

    results = []

    for target in targets:
        company = target["company"]
        for person in target["people"]:
            print(f"Verifying {person} at {company}...")
            result = await agent.verify_person(company, person)
            if result:
                results.append({"company": company, "person": person, "result": result})
            else:
                results.append(
                    {
                        "company": company,
                        "person": person,
                        "result": {"status": "Error"},
                    }
                )

    # Print final report
    print("\n--- Final Report ---")
    for item in results:
        res = item["result"]
        status = res.get("status", "Unknown")

        output_str = f"Company: {item['company']}\n"
        output_str += f"Person: {item['person']} -> Status: {status}"

        if status != "Verified":
            new_name = res.get("new_person_name", "N/A")
            new_url = res.get("new_person_url", "N/A")
            reason = res.get("reason", "")
            output_str += f" -> {reason}\n"
            output_str += f"New Recruiter: {new_name} ({new_url})"
        else:
            output_str += f" ({res.get('verified_linkedin_url', '')})"

        print(output_str)
        print("-" * 20)


if __name__ == "__main__":
    asyncio.run(main())
