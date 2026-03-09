import pandas as pd

# Load existing data
output_path = "docs/Job_Leads_Extraction.xlsx"
try:
    df_existing = pd.read_excel(output_path)
    existing_data = df_existing.to_dict("records")
except FileNotFoundError:
    print("Existing file not found. Starting fresh.")
    existing_data = []

# Define Recruiters
recruiter_koki = {
    "Poster Name": "Koki Otake",
    "Email ID": "-",  # Email not found, usually first.last@moneyforward.co.jp but not verified
    "LinkedIn Profile": "https://jp.linkedin.com/in/koki-otake",
    "Confidence Level": "High",
}

recruiter_tj = {
    "Poster Name": "TJ Yanagitsuru",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/tjyanagitsuru",
    "Confidence Level": "High",
}

recruiter_rui = {
    "Poster Name": "Rui Yamamoto",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/in/rui-yamamoto-52420467/",
    "Confidence Level": "High",
}


# Helper to build row
def build_row(company, job, lead):
    return {
        "Company Name": company,
        "Job Designation": job,
        "Poster Name": lead["Poster Name"],
        "Email ID": lead["Email ID"],
        "LinkedIn Profile": lead["LinkedIn Profile"],
        "Confidence Level": lead["Confidence Level"],
    }


# Read original file for rows 31-50 (indices 30-49)
df_orig = pd.read_excel("docs/aitf様_企業名募集職種調査.xlsx")
rows_31_50 = df_orig.iloc[30:50]

new_data = []
for idx, row in rows_31_50.iterrows():
    company = row["企業名（日本語正式名称）"].strip()
    job = row["募集職種"].strip()

    lead = recruiter_tj  # Default to TJ for general engineering

    # Specific Mapping Logic
    if "Kessai" in job:
        lead = recruiter_rui
    elif "Digital Bank" in job or "Global" in job or "English" in job:
        lead = recruiter_koki
    # Specific keywords often associated with Koki (International/Global focus)
    elif "Frontend" in job or "Backend" in job:
        # Check if it looks like a "Global" role based on English title vs Japanese company context
        # For Money Forward, pure English titles often go to Global team, but TJ handles Mid-Career too.
        # Let's stick to the Digital Bank / Global distinction for Koki.
        pass

    new_data.append(build_row(company, job, lead))

# Combine all
all_data = existing_data + new_data

# Create DataFrame
df_final = pd.DataFrame(all_data)

# Save to Excel
df_final.to_excel(output_path, index=False)
print(f"Updated leads saved to {output_path}")

# Print table for rows 31-50
print(
    "\n| Company Name | Job Designation | Poster Name | Email ID | LinkedIn Profile | Confidence Level |"
)
print("| :--- | :--- | :--- | :--- | :--- | :--- |")
for row in new_data:
    print(
        f"| {row['Company Name']} | {row['Job Designation']} | {row['Poster Name']} | {row['Email ID']} | {row['LinkedIn Profile']} | {row['Confidence Level']} |"
    )
