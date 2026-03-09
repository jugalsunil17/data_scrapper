from ddgs import DDGS
import time

queries = [
    "PayPay Card Recruiter LinkedIn",
    "PayPayカード 採用担当 LinkedIn",
    "Lunaris LLC Japan CEO LinkedIn",
    "Lunaris Software Engineer Recruiter",
    "Starley Inc. CEO LinkedIn",
    "Starley株式会社 採用 LinkedIn",
    "Way Equity Partners CEO LinkedIn",
    "Way Equity Partners Tech Lead LinkedIn",
    "REGALI Inc. CEO LinkedIn",
    "REGALI株式会社 採用 LinkedIn",
    "TECH CREW株式会社 代表取締役 LinkedIn",
    "monoya Inc. CEO LinkedIn",
    "monoya株式会社 採用 LinkedIn",
]

print("Searching for recruiters (Rows 164-183)...")
with DDGS() as ddgs:
    for q in queries:
        print(f"\n--- Query: {q} ---")
        try:
            results = list(ddgs.text(q, max_results=2))
            for r in results:
                print(f"Title: {r['title']}")
                print(f"Link: {r['href']}")
                print(f"Snippet: {r['body']}\n")
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(1)
