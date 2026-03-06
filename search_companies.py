from ddgs import DDGS
import time

queries = [
    "株式会社KOMODO 採用担当 Recruiter LinkedIn",
    "HENNGE株式会社 採用担当 Recruiter LinkedIn",
    "マネーフォワードｉ株式会社 採用担当 Recruiter LinkedIn",
]

print("Searching for key recruiters...")
with DDGS() as ddgs:
    for q in queries:
        print(f"\n--- Query: {q} ---")
        try:
            results = list(ddgs.text(q, max_results=3))
            for r in results:
                print(f"Title: {r['title']}")
                print(f"Link: {r['href']}")
                print(f"Snippet: {r['body']}\n")
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(1)
