from ddgs import DDGS
import time

queries = [
    "Ultra Tendency Japan CEO LinkedIn",
    "AssetHub Inc. Shunsuke K LinkedIn",  # Guess
    "Scene Inc. CEO Jonathan Boyd LinkedIn",
    "DeepX CEO LinkedIn",
    "scoville CEO LinkedIn",
    "DEGICA CEO LinkedIn",
    "Raksul CTO LinkedIn",  # Tech focused
    "Spike Studio Naoharu Egashira LinkedIn",
    "Spacely CEO Hirokazu Morita LinkedIn",
    "Tektome Representative Director LinkedIn",
    "iKHOR Japan Coco Nitta LinkedIn",
    "amptalk CEO LinkedIn",
    "SLACKER APPS CEO LinkedIn",  # Try searching company name in JP
    "SLACKER APPS株式会社 代表取締役",
    "Shippio CEO LinkedIn",
]

print("Refining search for specific executives (Rows 112-142)...")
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
