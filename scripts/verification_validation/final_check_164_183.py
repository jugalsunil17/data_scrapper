from ddgs import DDGS
import time

queries = [
    "Kent Way Equity Partners LinkedIn",
    "REGALI株式会社 CEO",
    "Lunaris合同会社 代表",
    "Starley株式会社 代表",
    "monoya株式会社 代表",
]

print("Final check for missing executives...")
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
