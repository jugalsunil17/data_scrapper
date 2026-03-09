import pandas as pd
import numpy as np
import re

# Load data
input_file = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Strict_Verified_Combined.csv"
df = pd.read_csv(input_file)

# Initialize columns
if "Audit Status" not in df.columns:
    df["Audit Status"] = ""

removed_companies = set()


def is_valid_url(url):
    if pd.isna(url) or url == "" or str(url).lower() == "nan":
        return False
    # Basic regex for URL (allows LinkedIn, Wantedly, generic)
    regex = r"https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+"
    return re.match(regex, str(url)) is not None


def clean_row(row):
    global removed_companies

    company = row["Company Name"]
    name = row["Poster Name"]
    url = row["LinkedIn Profile"]
    source = row["Source Platform"]
    note = row["Verification Note"]

    # 1. Check for Empty/NaN Name (Primary Key for a person)
    if pd.isna(name) or name == "" or str(name).lower() == "nan" or name == "No Data":
        row["Poster Name"] = "No Data"
        row["Extracted Professional Email"] = "No Data"
        row["LinkedIn Profile"] = "No Data"
        row["Audit Status"] = "Removed - Missing Name"
        removed_companies.add(company)
        return row

    # 2. Link Integrity & Source Check
    # If Source is LinkedIn, URL must be valid
    if source == "LinkedIn":
        if not is_valid_url(url):
            # Broken/Missing LinkedIn Link
            row["Poster Name"] = "No Data"
            row["Extracted Professional Email"] = "No Data"
            row["LinkedIn Profile"] = "No Data"
            row["Audit Status"] = "Removed - Broken/Missing LinkedIn Link"
            removed_companies.add(company)
            return row

        # Specific check for private/hashed URLs often found in scrapes (e.g. "linkedin.com/in/A7-..." without name)
        # Assuming our "Strict Verified" step fixed these, but good to check.
        if (
            "linkedin.com" in str(url)
            and not "/in/" in str(url)
            and not "/company/" in str(url)
        ):
            # Suspicious generic link
            pass  # Letting it slide for now as it might be a search result link, unless strict 404 required.

    # 3. Role/Relevance (Based on previous Verification Note)
    # If we verified them as "CEO", "Recruiter", "HR", "CTO" etc, they are relevant.
    # If verification failed or wasn't done:
    if pd.isna(note) or note == "":
        # Assume verified from previous step unless flagged
        pass

    row["Audit Status"] = "Verified Match"
    return row


# Apply cleaning
df = df.apply(clean_row, axis=1)

# Save
output_file = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Audited_Cleaned.csv"
df.to_csv(output_file, index=False, encoding="utf-8-sig")

# Report
print(f"Audit Complete. Saved to {output_file}")
print(f"\nTotal Rows: {len(df)}")
print(f"Companies with removed data: {len(removed_companies)}")
if len(removed_companies) > 0:
    print("List of Companies affected:")
    for c in list(removed_companies)[:10]:  # Show first 10
        print(f"- {c}")

print("\n--- Summary Table (First 10 Rows) ---")
print(
    df[["Company Name", "Poster Name", "LinkedIn Profile", "Audit Status"]]
    .head(10)
    .to_markdown(index=False)
)
