import asyncio
import os
import sys
from verify_people import VerificationAgent
from dotenv import load_dotenv


class CustomVerificationAgent(VerificationAgent):
    async def verify_person(
        self, company_name: str, person_name: str, job_title: str = "Recruiter/HR"
    ) -> dict:
        from browser_use import Agent, BrowserProfile, Controller
        from src.agent import _extract_json, _USER_AGENTS
        import random

        task = f"""
        Task: Verify if {person_name} is the correct contact for recruitment at {company_name}.
        
        1. Search for "{person_name} {company_name}" and the company size/status.
        2. Determine if {person_name} is still at the company.
        3. Determine if the company is a small startup where the CEO/CTO might handle recruitment, or a large company where they wouldn't.
        
        Rules:
        - If {person_name} is a Recruiter/HR and still there -> Status: "Verified".
        - If {person_name} is a C-level exec (CEO/CTO/etc):
            - If the company is SMALL (<50 employees) and they likely handle hiring -> Status: "Verified".
            - If the company is LARGE or Public, they are "Too Senior" -> You MUST find a dedicated Recruiter/HR person. Search for "{company_name} recruiter LinkedIn" or similar.
        - If {person_name} has LEFT the company -> You MUST find a NEW Recruiter/HR person.
        - If you cannot verify them at all, or they are not found -> Status: "Not Found".
        
        CRITICAL: If the status is "Too Senior" or "Left", you MUST populate "new_person_name" and "new_person_url" with a valid replacement. Do not leave them empty if you can find someone.
        
        Output JSON format:
        {{
            "original_person": "{person_name}",
            "status": "Verified" | "Too Senior" | "Left" | "Not Found",
            "new_person_name": "<New Name if needed, else empty>",
            "new_person_url": "<New LinkedIn URL if needed, else empty>",
            "reason": "<Explanation, e.g. 'CEO of small startup', 'Left company', 'Company is too large for CEO to recruit'>",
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
            print(f"Raw output for {company_name}: {raw_output}")

            result = _extract_json(raw_output)
            return result
        except Exception as exc:
            print(f"Verification failed for {company_name}: {exc}")
            return None


async def main():
    load_dotenv()
    if not os.getenv("GOOGLE_API_KEY"):
        print("GOOGLE_API_KEY not set")
        return

    agent = CustomVerificationAgent(headless=True)

    targets = [
        {"company": "Way Equity Partners", "people": ["Kent Monma"]},
        {"company": "TECH CREW", "people": ["Dore Gustavo"]},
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
            reason = res.get("reason", "")
            output_str += f" ({res.get('verified_linkedin_url', '')})"
            if reason:
                output_str += f"\nReason: {reason}"

        print(output_str)
        print("-" * 20)


if __name__ == "__main__":
    asyncio.run(main())
