from ddgs import DDGS
import time

queries = [
    "Money Forward Engineering Recruiter LinkedIn",
    "Money Forward Talent Acquisition Manager LinkedIn",
    "Money Forward Kessai Recruiter LinkedIn",
    "Money Forward Cloud Recruiter LinkedIn",
    "Money Forward Mid-Career Recruiter LinkedIn",
    "Money Forward Global Hiring Recruiter LinkedIn",
]

print("Searching for Money Forward recruiters...")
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
