from ddgs import DDGS
import time

queries = [
    "Givery 採用担当 名前",
    "Octopus Energy Japan People Team LinkedIn",
    "Octopus Energy Japan HR LinkedIn",
    "Rapyuta Robotics Lead Talent Acquisition Partner LinkedIn",
    "Visual Alpha CEO LinkedIn",
    "ExaWizards HRBP LinkedIn",
    "ExaWizards 半田 頼敬 LinkedIn",  # Re-verifying Handa-san
]

print("Final targeted search...")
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
