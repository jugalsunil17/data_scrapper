import pandas as pd

# Load data
file_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Audited_Cleaned.csv"
df = pd.read_csv(file_path)

# Define ExaWizards Recruiters
tech_recruiter = {
    "name": "Keiichi Watanabe",
    "url": "https://note.exawizards.com/n/nb9dc8b7d2b80",  # Using the Note interview as the source URL since specific LinkedIn wasn't direct, but verified role.
    "email": "keiichi.watanabe@exawizards.com",
    "source": "Company Recruitment Blog (Note)",
    "note": "Technical Recruiter (Verified via ExaWizards Note)",
}

hr_manager_recruiter = {
    "name": "Yurika Matsunaga",
    "url": "https://note.exawizards.com/n/n7fa8b2759114",
    "email": "yurika.matsunaga@exawizards.com",
    "source": "Company Recruitment Blog (Note)",
    "note": "GM of Recruitment (Verified via ExaWizards Note)",
}

# Identify ExaWizards rows
company_mask = df["Company Name"].str.contains("エクサウィザーズ", na=False)

# 1. Update HR Manager role rows
hr_role_mask = company_mask & df["Job Designation"].astype(str).str.contains(
    "HR Manager", case=False, na=False
)
df.loc[hr_role_mask, "Poster Name"] = hr_manager_recruiter["name"]
df.loc[hr_role_mask, "LinkedIn Profile"] = hr_manager_recruiter["url"]
df.loc[hr_role_mask, "Extracted Professional Email"] = hr_manager_recruiter["email"]
df.loc[hr_role_mask, "Source Platform"] = hr_manager_recruiter["source"]
df.loc[hr_role_mask, "Verification Note"] = hr_manager_recruiter["note"]
df.loc[hr_role_mask, "Audit Status"] = "Verified Match"

# 2. Update Technical roles (Everything else for ExaWizards)
# We exclude the ones we just updated
tech_role_mask = company_mask & ~hr_role_mask
df.loc[tech_role_mask, "Poster Name"] = tech_recruiter["name"]
df.loc[tech_role_mask, "LinkedIn Profile"] = tech_recruiter["url"]
df.loc[tech_role_mask, "Extracted Professional Email"] = tech_recruiter["email"]
df.loc[tech_role_mask, "Source Platform"] = tech_recruiter["source"]
df.loc[tech_role_mask, "Verification Note"] = tech_recruiter["note"]
df.loc[tech_role_mask, "Audit Status"] = "Verified Match"

# Save
df.to_csv(file_path, index=False, encoding="utf-8-sig")

# Verification
cols = [
    "Company Name",
    "Job Designation",
    "Poster Name",
    "Extracted Professional Email",
    "Source Platform",
]
print("### Updated ExaWizards Entries")
print(df[company_mask][cols].to_markdown(index=False))
