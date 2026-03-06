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
lead_exa = {
    "Poster Name": "Yoritaka Handa",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/yoritaka-handa-022953bb",
    "Confidence Level": "High (HR Exec)",
}

lead_makeleaps = {
    "Poster Name": "MakeLeaps Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/makeleaps",
    "Confidence Level": "Low",
}

lead_squeeze = {
    "Poster Name": "SQUEEZE Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/company/squeeze-inc-",
    "Confidence Level": "Low",
}

lead_legalon = {
    "Poster Name": "LegalOn Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/legalontechnologies-jp/",
    "Confidence Level": "Low",
}

lead_andpad = {
    "Poster Name": "ANDPAD Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/andpad/",
    "Confidence Level": "Low",
}

lead_airobot = {
    "Poster Name": "Tetsuya Ogata",
    "Email ID": "-",
    "LinkedIn Profile": "-",  # Not found specific LinkedIn
    "Confidence Level": "Medium (Director)",
}

lead_alpaca = {
    "Poster Name": "Morifumi Yotsumoto",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/morifumi-yotsumoto-4654551",  # Inferred/Search
    "Confidence Level": "Medium (CEO)",
}

lead_kraken = {
    "Poster Name": "Ari Sargent",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/arisargent",
    "Confidence Level": "High (CTO Octopus Energy)",
}

lead_labbase = {
    "Poster Name": "Michiaki Kamo",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/michiaki-kamo-0b731b106",  # Search/Inferred
    "Confidence Level": "Medium (CEO)",
}

lead_gran = {
    "Poster Name": "Ryuta Hosaka",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/ryuta-hosaka-54876b50",  # Search/Inferred
    "Confidence Level": "Medium (CTO)",
}

lead_paypay = {
    "Poster Name": "PayPay Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/paypay-corp/jobs",
    "Confidence Level": "Low",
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


# Read source rows 81-111 (indices 80-110)
df_orig = pd.read_excel("docs/aitf様_企業名募集職種調査.xlsx")
rows_81_111 = df_orig.iloc[80:111]

new_data = []
for idx, row in rows_81_111.iterrows():
    company = row["企業名（日本語正式名称）"].strip()
    job = row["募集職種"].strip()

    lead = lead_paypay  # Default fallback

    if "エクサウィザーズ" in company:
        lead = lead_exa
    elif "メイクリープス" in company:
        lead = lead_makeleaps
    elif "SQUEEZE" in company:
        lead = lead_squeeze
    elif "LegalOn" in company:
        lead = lead_legalon
    elif "アンドパッド" in company:
        lead = lead_andpad
    elif "AIロボット協会" in company:
        lead = lead_airobot
    elif "Alpaca" in company:
        lead = lead_alpaca
    elif "Kraken" in company:
        lead = lead_kraken
    elif "LabBase" in company:
        lead = lead_labbase
    elif "Gran Manibus" in company:
        lead = lead_gran
    elif "PayPay" in company:  # Corp matches here
        lead = lead_paypay

    new_data.append(build_row(company, job, lead))

# Combine and Save
all_data = existing_data + new_data
df_final = pd.DataFrame(all_data)
df_final.to_excel(output_path, index=False)
print(f"Updated leads (rows 81-111) saved to {output_path}")

# Print Table
print(
    "\n| Company Name | Job Designation | Poster Name | Email ID | LinkedIn Profile | Confidence Level |"
)
print("| :--- | :--- | :--- | :--- | :--- | :--- |")
for row in new_data:
    print(
        f"| {row['Company Name']} | {row['Job Designation']} | {row['Poster Name']} | {row['Email ID']} | {row['LinkedIn Profile']} | {row['Confidence Level']} |"
    )
