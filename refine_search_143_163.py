from ddgs import DDGS
import time

queries = [
    "Shippio CEO LinkedIn",
    "Shippio HR LinkedIn",
    "Piece Inc. Japan CEO LinkedIn",
    "Mitsucari CEO LinkedIn",  # MeetsMore in English
    "Recursive Inc CEO LinkedIn",
    "Cybozu HR Manager LinkedIn",
    "Synspective Recruiter LinkedIn",
    "Joyz Inc CEO LinkedIn",
    "TableCheck HR Manager LinkedIn",
    "Belong Inc CEO LinkedIn",  # Belong Inc (Itochu subsidiary usually)
    "Limit Break Gabriel Leydon LinkedIn",  # CEO of Limit Break
    "Limit Break HR LinkedIn",
    "THECOO CEO LinkedIn",
    "Wovn Technologies CEO LinkedIn",
    "lowiro CEO LinkedIn",
]

print("Refining search for Executives/HR (Rows 143-163)...")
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
