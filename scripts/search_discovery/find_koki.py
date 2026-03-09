from ddgs import DDGS
import time

queries = [
    "site:linkedin.com/in Koki Otake Money Forward",
    "Koki Otake Recruiter Money Forward",
]

print("Searching for Koki Otake LinkedIn...")
with DDGS() as ddgs:
    for q in queries:
        print(f"\n--- Query: {q} ---")
        try:
            results = list(ddgs.text(q, max_results=1))
            for r in results:
                print(f"Title: {r['title']}")
                print(f"Link: {r['href']}")
                print(f"Snippet: {r['body']}\n")
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(1)
