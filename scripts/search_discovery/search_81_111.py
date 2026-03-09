from ddgs import DDGS
import time

queries = [
    "MakeLeaps 採用担当 Recruiter LinkedIn",
    "株式会社SQUEEZE 採用担当 Recruiter LinkedIn",
    "LegalOn Technologies Recruiter LinkedIn",
    "ANDPAD 採用担当 Recruiter LinkedIn",
    "一般社団法人AIロボット協会 採用担当 Recruiter LinkedIn",
    "AlpacaJapan Recruiter LinkedIn",
    "Kraken Technologies Japan Recruiter LinkedIn",
    "LabBase Recruiter LinkedIn",
    "Gran Manibus Recruiter LinkedIn",
    "PayPay Corporation Recruiter LinkedIn",  # Distinction from Securities
]

print("Searching for new company recruiters (Rows 81-111)...")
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
