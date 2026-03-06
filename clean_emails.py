import pandas as pd
import re

# Load the batch file
file_path = "docs/Job_Leads_Full_Batch_1-50.xlsx"
df = pd.read_excel(file_path)

# Regex for strict email validation (no Japanese characters, no parentheses)
email_pattern = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")


def clean_email(row):
    email = str(row["Email ID"]).strip()
    status = str(row["Email Status"]).strip()

    # 1. Check strict syntax first
    if not email_pattern.match(email):
        return "-", "Invalid Syntax"

    # 2. Keep only Verified
    if status == "Verified":
        return email, "Verified"

    # Remove everything else (Likely, Unverified, Invalid)
    return "-", "Removed (Not Verified)"


# Apply cleaning
for idx, row in df.iterrows():
    new_email, new_status = clean_email(row)
    df.at[idx, "Email ID"] = new_email
    df.at[idx, "Email Status"] = new_status

# Save
df.to_excel(file_path, index=False)
print(f"Cleaned emails in {file_path}. Kept only strictly verified and valid formats.")
print(
    df[["Company Name", "Poster Name", "Email ID", "Email Status"]].head(20).to_string()
)
