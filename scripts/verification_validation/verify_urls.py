from ddgs import DDGS
import time

queries = ["Koki Otake Money Forward LinkedIn", "TJ Yanagitsuru Money Forward LinkedIn"]

print("Verifying URLs...")
with DDGS() as ddgs:
    for q in queries:
        print(f"\n--- Query: {q} ---")
        try:
            results = list(ddgs.text(q, max_results=1))
            for r in results:
                print(f"Title: {r['title']}")
                print(f"Link: {r['href']}")
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(1)
