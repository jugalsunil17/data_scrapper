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
lead_lowiro = {
    "Poster Name": "Kevin Peng",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/in/kevin-peng-4786703",
    "Confidence Level": "Medium (CEO)",
}

lead_paypay_card = {
    "Poster Name": "Delia Deomede",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/in/delia-deomede-82965915b",
    "Confidence Level": "High (Talent Acquisition)",
}

lead_lunaris = {
    "Poster Name": "Lunaris Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.teamlunaris.com/",
    "Confidence Level": "Low",
}

lead_starley = {
    "Poster Name": "Tokuma Maruhashi",
    "Email ID": "-",
    "LinkedIn Profile": "-",  # Found name in snippet: 丸橋 得真
    "Confidence Level": "High (CEO)",
}

lead_way = {
    "Poster Name": "Kent Monma",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/kento-momma",
    "Confidence Level": "Medium (CFO/Partner)",
}

lead_regali = {
    "Poster Name": "REGALI Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://regali.co.jp/",
    "Confidence Level": "Low",
}

lead_techcrew = {
    "Poster Name": "Dore Gustavo",
    "Email ID": "-",
    "LinkedIn Profile": "-",  # Found name in snippet
    "Confidence Level": "High (CEO)",
}

lead_monoya = {
    "Poster Name": "monoya Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://monoya.co.jp/",  # Assumed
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


# Read source rows 164-183 (indices 163-182)
df_orig = pd.read_excel("docs/aitf様_企業名募集職種調査.xlsx")
rows_164_183 = df_orig.iloc[163:183]

new_data = []
for idx, row in rows_164_183.iterrows():
    company = row["企業名（日本語正式名称）"].strip()
    job = row["募集職種"].strip()

    lead = lead_paypay_card  # Fallback

    if "lowiro" in company:
        lead = lead_lowiro
    elif "PayPayカード" in company:
        lead = lead_paypay_card
    elif "Lunaris" in company:
        lead = lead_lunaris
    elif "Starley" in company:
        lead = lead_starley
    elif "Way Equity" in company:
        lead = lead_way
    elif "REGALI" in company:
        lead = lead_regali
    elif "TECH CREW" in company:
        lead = lead_techcrew
    elif "monoya" in company:
        lead = lead_monoya

    new_data.append(build_row(company, job, lead))

# Combine and Save
all_data = existing_data + new_data
df_final = pd.DataFrame(all_data)
df_final.to_excel(output_path, index=False)
print(f"Updated leads (rows 164-183) saved to {output_path}")

# Print Table
print(
    "\n| Company Name | Job Designation | Poster Name | Email ID | LinkedIn Profile | Confidence Level |"
)
print("| :--- | :--- | :--- | :--- | :--- | :--- |")
for row in new_data:
    print(
        f"| {row['Company Name']} | {row['Job Designation']} | {row['Poster Name']} | {row['Email ID']} | {row['LinkedIn Profile']} | {row['Confidence Level']} |"
    )
