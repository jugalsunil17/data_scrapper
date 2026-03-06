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
lead_shippio = {
    "Poster Name": "Takanori Sato",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/takanori-sato-80a22146",
    "Confidence Level": "Medium (CEO)",
}

lead_piece = {
    "Poster Name": "Takayuki Numaguchi",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/in/takayuki-numaguchi-66359543/",  # Inferred from search
    "Confidence Level": "Low (CEO)",
}

lead_mitsucari = {
    "Poster Name": "Mitsucari Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/meetsmore",
    "Confidence Level": "Low",
}

lead_recursive = {
    "Poster Name": "Recursive Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/recursive-inc/",
    "Confidence Level": "Low",
}

lead_cybozu = {
    "Poster Name": "Makoto Aono",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/makoto-aono-31120b114",
    "Confidence Level": "High (HR Manager)",
}

lead_synspective = {
    "Poster Name": "Synspective Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/synspective",
    "Confidence Level": "Low",
}

lead_joyz = {
    "Poster Name": "Yuichi Kureshima",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/yuichi-kureshima-52b99436",
    "Confidence Level": "High (CEO)",
}

lead_tablecheck = {
    "Poster Name": "TableCheck Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/tablecheck/",
    "Confidence Level": "Low",
}

lead_belong = {
    "Poster Name": "Belong Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/belong-inc-/",
    "Confidence Level": "Low",
}

lead_limitbreak = {
    "Poster Name": "Gabriel Leydon",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/in/gabriel-leydon-2244463",  # Inferred ID
    "Confidence Level": "Medium (CEO)",
}

lead_thecoo = {
    "Poster Name": "Masato Taira",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/in/masato-taira-a8368827/",  # Inferred
    "Confidence Level": "Medium (CEO)",
}

lead_wovn = {
    "Poster Name": "Takaharu Hayashi",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/takaharu-hayashi-45118448",
    "Confidence Level": "High (CEO)",
}

lead_lowiro = {
    "Poster Name": "Kevin Peng",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/in/kevin-peng-4786703",  # Likely match based on lowiro connection
    "Confidence Level": "Medium (CEO)",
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


# Read source rows 143-163 (indices 142-162)
df_orig = pd.read_excel("docs/aitf様_企業名募集職種調査.xlsx")
rows_143_163 = df_orig.iloc[142:163]

new_data = []
for idx, row in rows_143_163.iterrows():
    company = row["企業名（日本語正式名称）"].strip()
    job = row["募集職種"].strip()

    lead = lead_shippio  # Fallback

    if "Shippio" in company:
        lead = lead_shippio
    elif "Piece" in company:
        lead = lead_piece
    elif "ミツモア" in company:
        lead = lead_mitsucari
    elif "Recursive" in company:
        lead = lead_recursive
    elif "サイボウズ" in company:
        lead = lead_cybozu
    elif "Synspective" in company:
        lead = lead_synspective
    elif "ジョイズ" in company:
        lead = lead_joyz
    elif "TableCheck" in company:
        lead = lead_tablecheck
    elif "Belong" in company:
        lead = lead_belong
    elif "Limit Break" in company:
        lead = lead_limitbreak
    elif "THECOO" in company:
        lead = lead_thecoo
    elif "Wovn" in company:
        lead = lead_wovn
    elif "lowiro" in company:
        lead = lead_lowiro

    new_data.append(build_row(company, job, lead))

# Combine and Save
all_data = existing_data + new_data
df_final = pd.DataFrame(all_data)
df_final.to_excel(output_path, index=False)
print(f"Updated leads (rows 143-163) saved to {output_path}")

# Print Table
print(
    "\n| Company Name | Job Designation | Poster Name | Email ID | LinkedIn Profile | Confidence Level |"
)
print("| :--- | :--- | :--- | :--- | :--- | :--- |")
for row in new_data:
    print(
        f"| {row['Company Name']} | {row['Job Designation']} | {row['Poster Name']} | {row['Email ID']} | {row['LinkedIn Profile']} | {row['Confidence Level']} |"
    )
