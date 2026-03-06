================================================================================
              THE 2-PERSON AGENTIC SCRAPER IMPLEMENTATION PLAN
================================================================================

--------------------------------------------------------------------------------
ROLE 1: DEVELOPER A - THE PIPELINE & INFRASTRUCTURE ENGINEER
Goal: Build the shell that feeds data into the AI and safely stores the output.
--------------------------------------------------------------------------------
1. Data Ingestion & Normalization:
   - Write a script to load the 200 rows of data (CSV/JSON).
   - Clean the inputs (e.g., extract the base URL from the provided links,
     normalize company names by removing "株式会社" so search queries are cleaner).

2. The "Search & Routing" Function:
   - Don't send the AI blindly to Google. Build a lightweight pre-search step
     using `duckduckgo-search` (Python).
   - Create a function that takes the company name and position, and returns
     the top 3 likely URLs (e.g., the specific Wantedly page, the LinkedIn
     search URL, and the company's /recruit page). Pass these targeted URLs
     to Developer B's agent.

3. Concurrency & Rate Limiting:
   - Wrap Developer B's agent in an asynchronous loop (`asyncio`).
   - Implement staggered delays (e.g., random sleep of 15-45 seconds between
     runs) and retry logic for when the AI agent fails or hits a hard CAPTCHA.

4. Data Export & Logging:
   - Catch the structured Pydantic objects returned by the Agent and append
     them to a final output CSV.
   - Set up logging to record *why* a failure happened (e.g., "Timeout", "No
     Contact Found").

--------------------------------------------------------------------------------
ROLE 2: DEVELOPER B - THE AGENT & INTELLIGENCE ENGINEER
Goal: Build the Gemini-powered brain that navigates pages and extracts data.
--------------------------------------------------------------------------------
1. Framework Setup (`browser-use` + Gemini 2.0 Flash):
   - Initialize the `Agent` framework connected to your Gemini API key.
   - Configure the browser settings (headless=False for testing, custom User
     Agent to bypass basic bot blockers).

2. Strict Output Schema Design:
   - Define a Pydantic model for the exact output you need:
     class Lead(BaseModel):
         target_name: str
         target_title: str
         source_url: str
         confidence_score: int (1-10)
         predicted_email: str | None

3. Master Prompt Engineering (Cross-Lingual):
   - Write the system instructions. Crucially, teach the agent how to navigate
     Japanese sites.
   - Example rules to code into the prompt:
     * "If on Wantedly, look for the 'メンバー' (Members) section."
     * "If on an English site, look for 'Hiring Manager' or 'Recruiter'."
     * "If you hit a login wall on LinkedIn, stop and search the person's name
       on Google instead."

4. The "Email Guesser" Logic:
   - Add a custom tool/function to the agent. If it finds the name "Taro Tanaka"
     and the domain "paypay-sec.co.jp", instruct it to generate standard
     permutations (t.tanaka@..., tanaka@...) and validate them if possible.

THE INTEGRATION PHASE (Merge & Test)
--------------------------------------------------------------------------------
- Dev A passes 5 hardcoded test rows to Dev B's agent.
- Run the agent with UI visible (`headless=False`) so both of you can watch
  Gemini control the browser.
- Fix the edge cases (e.g., the agent gets stuck on cookie consent banners).
- Once the 5 test rows work, Dev A kicks off the batch script for all 200 rows.