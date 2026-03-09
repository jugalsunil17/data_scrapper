from ddgs import DDGS
import time

queries = [
    "PayPay証券 Product Designer 採用担当 Recruiter LinkedIn",
    "PayPay証券 QA Manager 採用担当 Recruiter LinkedIn",
    "株式会社Mico Bilingual Engineering Manager 採用担当 Recruiter LinkedIn",
    "株式会社Mico Fullstack Lead Engineer 採用担当 Recruiter LinkedIn",
    "株式会社Mico QA Manager 福田 真之 Recruiter LinkedIn",
]

print("Searching...")
with DDGS() as ddgs:
    for q in queries:
        print(f"\n--- Query: {q} ---")
        try:
            results = list(ddgs.text(q, max_results=3))
            for r in results:
                print(f"Title: {r['title']}")
                print(f"Link: {r['href']}")
                print(f"Snippet: {r['body']}\n")
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(1)
