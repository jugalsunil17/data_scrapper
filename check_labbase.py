from ddgs import DDGS
import time

queries = [
    "株式会社LabBase 代表取締役",
    "LabBase Inc. Japan CEO",
    "PayPay株式会社 採用責任者 LinkedIn",
]

print("Quick check for LabBase & PayPay...")
with DDGS() as ddgs:
    for q in queries:
        print(f"\n--- Query: {q} ---")
        try:
            results = list(ddgs.text(q, max_results=1))
            for r in results:
                print(f"Title: {r['title']}")
                print(f"Snippet: {r['body']}\n")
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(1)
