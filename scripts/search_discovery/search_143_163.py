from ddgs import DDGS
import time

queries = [
    "Shippio Recruiting Team LinkedIn",
    "Piece Inc Japan CEO LinkedIn",  # "Piece" is vague, try CEO
    "MeetsMore Recruiter LinkedIn",  # 株式会社ミツモア
    "Recursive Inc Japan HR LinkedIn",
    "Cybozu Recruiter LinkedIn",
    "Synspective HR LinkedIn",
    "Joyz Inc Japan CEO LinkedIn",
    "TableCheck Recruiter LinkedIn",
    "Belong Inc Japan HR LinkedIn",
    "Limit Break Recruiter LinkedIn",
    "THECOO Recruiter LinkedIn",
    "Wovn Technologies HR LinkedIn",
    "lowiro japan CEO LinkedIn",
]

print("Searching for recruiters (Rows 143-163)...")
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
