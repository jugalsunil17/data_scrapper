from ddgs import DDGS
import time

queries = [
    "株式会社ギブリー 人事 Recruiter LinkedIn",
    "TGオクトパスエナジー HR Manager LinkedIn",
    "Rapyuta Robotics Talent Acquisition LinkedIn",
    "Visual Alpha HR LinkedIn",
    "ExaWizards 半田 頼敬 LinkedIn",
    "ExaWizards Recruiter LinkedIn",
]

print("Refining search for specific recruiters...")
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
