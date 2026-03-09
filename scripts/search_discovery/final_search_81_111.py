from ddgs import DDGS
import time

queries = [
    "LegalOn Technologies Japan Recruiter LinkedIn",
    "ANDPAD 人事 責任者 LinkedIn",
    "AlpacaJapan CEO LinkedIn",
    "LabBase CEO LinkedIn",
    "PayPay Corporation Talent Acquisition Manager LinkedIn",
    "PayPay株式会社 採用マネージャー LinkedIn",
]

print("Final targeted search for Rows 81-111...")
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
