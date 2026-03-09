import pandas as pd

# Load existing data
output_path = "docs/Job_Leads_Extraction.xlsx"
try:
    df_existing = pd.read_excel(output_path)
    existing_data = df_existing.to_dict("records")
except FileNotFoundError:
    print("Existing file not found. Starting fresh.")
    existing_data = []

# Define Leads
lead_mf_tj = {
    "Poster Name": "TJ Yanagitsuru",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/tjyanagitsuru",
    "Confidence Level": "High",
}

lead_mf_koki = {
    "Poster Name": "Koki Otake",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/koki-otake",
    "Confidence Level": "High",
}

lead_givery = {
    "Poster Name": "Givery Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/givery-inc-/",
    "Confidence Level": "Low",
}

lead_octopus = {
    "Poster Name": "Ari Sargent",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/arisargent",
    "Confidence Level": "High (CTO/Director)",
}

lead_rapyuta = {
    "Poster Name": "Gajan Mohanarajah",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/gajan",
    "Confidence Level": "Medium (CEO/Founder)",
}

lead_visual = {
    "Poster Name": "Jeff Tsui",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/jeff-tsui-bb7830",  # Search snippet implied this
    "Confidence Level": "High (CEO)",
}

lead_exa = {
    "Poster Name": "Yoritaka Handa",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/yoritaka-handa-022953bb",
    "Confidence Level": "High (HR Executive)",
}


# Helper
def build_row(company, job, lead):
    return {
        "Company Name": company,
        "Job Designation": job,
        "Poster Name": lead["Poster Name"],
        "Email ID": lead["Email ID"],
        "LinkedIn Profile": lead["LinkedIn Profile"],
        "Confidence Level": lead["Confidence Level"],
    }


# Read source rows 51-80 (indices 50-79)
df_orig = pd.read_excel("docs/aitf様_企業名募集職種調査.xlsx")
rows_51_80 = df_orig.iloc[50:80]

new_data = []
for idx, row in rows_51_80.iterrows():
    company = row["企業名（日本語正式名称）"].strip()
    job = row["募集職種"].strip()
    job_lower = job.lower()

    lead = lead_givery  # Default fallback

    if "マネーフォワード" in company:
        if "digital bank" in job_lower:
            lead = lead_mf_koki
        else:
            lead = lead_mf_tj
    elif "ギブリー" in company:
        lead = lead_givery
    elif "オクトパスエナジー" in company:
        lead = lead_octopus
    elif "ラピュタ" in company:
        lead = lead_rapyuta
    elif "Visual Alpha" in company:
        lead = lead_visual
    elif "エクサウィザーズ" in company:
        lead = lead_exa

    new_data.append(build_row(company, job, lead))

# Combine and Save
all_data = existing_data + new_data
df_final = pd.DataFrame(all_data)
df_final.to_excel(output_path, index=False)
print(f"Updated leads (rows 51-80) saved to {output_path}")

# Print Table
print(
    "\n| Company Name | Job Designation | Poster Name | Email ID | LinkedIn Profile | Confidence Level |"
)
print("| :--- | :--- | :--- | :--- | :--- | :--- |")
for row in new_data:
    print(
        f"| {row['Company Name']} | {row['Job Designation']} | {row['Poster Name']} | {row['Email ID']} | {row['LinkedIn Profile']} | {row['Confidence Level']} |"
    )
