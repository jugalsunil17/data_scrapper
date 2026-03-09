import pandas as pd
from ddgs import DDGS
import time
import re


def clean_text(text):
    if not isinstance(text, str):
        return ""
    return text.strip()


def search_lead(company, job_title):
    queries = [
        f'"{company}" "{job_title}" 採用担当 Recruiter LinkedIn',
        f'"{company}" Recruiter HR Manager LinkedIn',
        f'"{company}" "{job_title}" hiring manager',
    ]

    lead_info = {
        "Poster Name": "Not Found",
        "Email ID": "-",
        "LinkedIn Profile": "-",
        "Confidence Level": "Low",
    }

    print(f"Searching for: {company} - {job_title}")

    with DDGS() as ddgs:
        for q in queries:
            try:
                results = list(ddgs.text(q, max_results=3))
                for r in results:
                    snippet = r["body"] + " " + r["title"]
                    link = r["href"]

                    # Heuristic: Look for "Recruiter", "Talent Acquisition", "HR" near a name
                    # Simple check for LinkedIn URLs
                    if "linkedin.com/in/" in link:
                        lead_info["LinkedIn Profile"] = link
                        lead_info["Confidence Level"] = "Medium"

                        # Try to extract name from title or snippet
                        # Title often: "Name - Job Title - Company"
                        if " - " in r["title"]:
                            parts = r["title"].split(" - ")
                            possible_name = parts[0].strip()
                            if (
                                len(possible_name.split()) <= 3
                            ):  # Reasonable name length
                                lead_info["Poster Name"] = possible_name
                                lead_info["Confidence Level"] = "High"
                                return (
                                    lead_info  # Return early on high confidence match
                                )

                    # Email extraction (basic)
                    emails = re.findall(r"[\w\.-]+@[\w\.-]+\.\w+", snippet)
                    if emails:
                        lead_info["Email ID"] = emails[0]

            except Exception as e:
                print(f"Search error: {e}")

            time.sleep(1)  # Be nice to DDG

    return lead_info


# Load rows 11-30 (indices 10-29)
df = pd.read_excel("docs/aitf様_企業名募集職種調査.xlsx")
df_slice = df.iloc[10:30].copy()
df_slice = df_slice.rename(
    columns={"企業名（日本語正式名称）": "Company Name", "募集職種": "Job Designation"}
)

results = []

for idx, row in df_slice.iterrows():
    company = clean_text(row["Company Name"])
    job = clean_text(row["Job Designation"])

    lead = search_lead(company, job)

    results.append(
        {
            "Company Name": company,
            "Job Designation": job,
            "Poster Name": lead["Poster Name"],
            "Email ID": lead["Email ID"],
            "LinkedIn Profile": lead["LinkedIn Profile"],
            "Confidence Level": lead["Confidence Level"],
        }
    )

# Convert to DataFrame and save
df_results = pd.DataFrame(results)
df_results.to_csv("output/fast_search_results_11_30.csv", index=False)
print("Search complete. Saved to output/fast_search_results_11_30.csv")
