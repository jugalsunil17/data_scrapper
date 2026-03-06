from ddgs import DDGS
import time

queries = [
    "MakeLeaps 人事 Recruiter LinkedIn",
    "SQUEEZE Inc. HR LinkedIn",
    "LegalOn Technologies Talent Acquisition LinkedIn",
    "ANDPAD 採用担当 名前 LinkedIn",
    "一般社団法人AIロボット協会 理事 LinkedIn",  # Search for directors/board members if recruiter not found
    "AlpacaJapan HR Manager LinkedIn",
    "Kraken Technologies Japan Talent Acquisition LinkedIn",
    "LabBase HR LinkedIn",
    "Gran Manibus CEO LinkedIn",  # Small consulting firm, CEO might be hiring
    "PayPay Corporation Talent Acquisition LinkedIn",
]

print("Refining search for recruiter names (Rows 81-111)...")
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
