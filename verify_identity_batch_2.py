from ddgs import DDGS
import time

queries = [
    "KOMODO Japan LinkedIn",
    "KOMODO RecGame LinkedIn",  # RecGame is their main product
    "HENNGE Global LinkedIn",
    "Money Forward LinkedIn",
    "Money Forward Kessai LinkedIn",
]

print("Searching for verified company identities (Rows 10-50)...")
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
