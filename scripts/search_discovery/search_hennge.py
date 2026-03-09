from ddgs import DDGS
import time

queries = [
    "Lukas Reineke HENNGE job title",
    "HENNGE Talent Acquisition Manager LinkedIn",
]

print("Searching HENNGE details...")
with DDGS() as ddgs:
    for q in queries:
        print(f"\n--- Query: {q} ---")
        try:
            results = list(ddgs.text(q, max_results=2))
            for r in results:
                print(f"Title: {r['title']}")
                print(f"Snippet: {r['body']}\n")
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(1)
