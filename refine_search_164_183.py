from ddgs import DDGS
import time

queries = [
    "Lunaris Japan CEO LinkedIn",
    "Starley株式会社 代表取締役 Hidetaka Uto",
    "Way Equity Partners 代表取締役",
    "株式会社REGALI 代表取締役",
    "TECH CREW株式会社 代表取締役",
    "monoya株式会社 代表取締役",
]

print("Refining search for CEOs (Rows 164-183)...")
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
