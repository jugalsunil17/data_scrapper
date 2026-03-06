from ddgs import DDGS
import time

queries = [
    "Ultra Tendency Japan Recruiter LinkedIn",
    "AssetHub Inc. CEO LinkedIn",
    "Scene Inc. CEO LinkedIn",
    "Mantra Inc. Ishiwatari Shogo LinkedIn",  # CEO of Mantra
    "DeepX Recruiter LinkedIn",
    "scoville HR LinkedIn",
    "DEGICA Recruiter LinkedIn",
    "Raksul Tech Recruiter LinkedIn",
    "CADDi Global Recruiting LinkedIn",
    "Spike Studio CEO LinkedIn",
    "Autify Recruiter LinkedIn",
    "Spacely HR LinkedIn",
    "ZEALS Recruiter LinkedIn",
    "Tektome CEO LinkedIn",
    "iKHOR Japan CEO LinkedIn",
    "amptalk Recruiter LinkedIn",
    "SLACKER APPS CEO LinkedIn",
    "Shippio Recruiter LinkedIn",
]

print("Searching for recruiters (Rows 112-142)...")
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
