from ddgs import DDGS
import time

queries = [
    "株式会社ギブリー 採用担当 Recruiter LinkedIn",
    "TGオクトパスエナジー 採用担当 Recruiter LinkedIn",
    "Rapyuta Robotics Recruiter LinkedIn",
    "Visual Alpha Recruiter LinkedIn",
    "株式会社エクサウィザーズ 採用担当 Recruiter LinkedIn",
]

print("Searching for new company recruiters...")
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
