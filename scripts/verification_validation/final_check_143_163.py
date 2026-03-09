from ddgs import DDGS
import time

queries = [
    "Kevin Peng lowiro CEO LinkedIn",
    "lowiro Kevin Peng",
    "Limit Break CEO Gabriel Leydon LinkedIn",
    "Gabriel Leydon Limit Break email",
]

print("Final check for lowiro and Limit Break...")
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
