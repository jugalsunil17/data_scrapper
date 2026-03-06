from ddgs import DDGS
import time

queries = [
    "Loan Nguyen Money Forward Recruiter LinkedIn",
    "Money Forward Digital Bank Recruiter LinkedIn",
    "Money Forward Cloud HRBP LinkedIn",
]

print("Searching for Money Forward Division Recruiters...")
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
