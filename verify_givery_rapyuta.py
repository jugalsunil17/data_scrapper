from ddgs import DDGS
import time

queries = [
    "Givery HR Taiki Nishiyama",
    "Rapyuta Robotics Recruiter Mina LinkedIn",
    "Rapyuta Robotics HR Manager LinkedIn",
]

print("Final check for Givery and Rapyuta...")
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
