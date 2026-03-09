from ddgs import DDGS
import time

queries = [
    # Verify Company Identity (JP Name -> LinkedIn English Name)
    "PayPay証券株式会社 LinkedIn",
    "PayPay Securities LinkedIn",
    "株式会社Mico LinkedIn",  # Often tricky, might be Mico World or Mico Inc?
    "Mico Inc Japan LinkedIn",
    "トレジャーデータ株式会社 LinkedIn",
    "Treasure Data LinkedIn",
]

print("Searching for verified company identities (Rows 0-9)...")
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
