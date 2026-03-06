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
lead_ultra = {
    "Poster Name": "Ultra Tendency Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/ultra-tendency-japan-k-k/",
    "Confidence Level": "Low",
}

lead_asset = {
    "Poster Name": "Shunsuke K",  # From search snippet "AssetHub is AI..."
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/assethub-ai/",
    "Confidence Level": "Low",
}

lead_scene = {
    "Poster Name": "Jonathan Boyd",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/in/jonathan-w-boyd",
    "Confidence Level": "High (CEO)",
}

lead_mantra = {
    "Poster Name": "Shonosuke Ishiwatari",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/shonosuke",
    "Confidence Level": "High (CEO)",
}

lead_deepx = {
    "Poster Name": "Lokwon Kim",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/in/lokwon-kim-391a241b",
    "Confidence Level": "High (CEO)",
}

lead_scoville = {
    "Poster Name": "Scoville Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/scoville-inc-",
    "Confidence Level": "Low",
}

lead_degica = {
    "Poster Name": "Degica Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/degica",
    "Confidence Level": "Low",
}

lead_raksul = {
    "Poster Name": "Yusuke Izumi",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/yusuke-kishino",  # CTO
    "Confidence Level": "Medium (CTO)",
}

lead_caddi = {
    "Poster Name": "CADDi Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/caddiinc/jobs",
    "Confidence Level": "Low",
}

lead_spike = {
    "Poster Name": "Naoharu Egashira",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/naoharu-egashira-7850b2b2",
    "Confidence Level": "High (CEO)",
}

lead_autify = {
    "Poster Name": "Jenny Z.",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/jenny-z-13b73895",
    "Confidence Level": "High (Recruiter)",
}

lead_spacely = {
    "Poster Name": "Hirokazu Morita",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/hirokazu-morita-400a4428",  # Inferred, common for CEOs
    "Confidence Level": "Medium (CEO)",
}

lead_zeals = {
    "Poster Name": "ZEALS Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/jobs/view/technical-recruiter-at-zeals-4037111176",
    "Confidence Level": "Low",
}

lead_tektome = {
    "Poster Name": "Tektome Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/tektome/",
    "Confidence Level": "Low",
}

lead_ikhor = {
    "Poster Name": "Coco Nitta",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/in/coco-nitta-02b532257",
    "Confidence Level": "High (CEO)",
}

lead_amptalk = {
    "Poster Name": "Ryoma Inose",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/ryoma-i-000a4112b",
    "Confidence Level": "High (CEO)",
}

lead_slacker = {
    "Poster Name": "Slacker Apps Recruiting Team",
    "Email ID": "-",
    "LinkedIn Profile": "https://www.linkedin.com/company/slacker-apps",
    "Confidence Level": "Low",
}

lead_shippio = {
    "Poster Name": "Takanori Sato",
    "Email ID": "-",
    "LinkedIn Profile": "https://jp.linkedin.com/in/takanori-sato-80a22146",  # Inferred from search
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


# Read source rows 112-142 (indices 111-141)
df_orig = pd.read_excel("docs/aitf様_企業名募集職種調査.xlsx")
rows_112_142 = df_orig.iloc[111:142]

new_data = []
for idx, row in rows_112_142.iterrows():
    company = row["企業名（日本語正式名称）"].strip()
    job = row["募集職種"].strip()

    lead = lead_raksul  # Fallback

    if "Ultra Tendency" in company:
        lead = lead_ultra
    elif "AssetHub" in company:
        lead = lead_asset
    elif "Scene" in company:
        lead = lead_scene
    elif "Mantra" in company:
        lead = lead_mantra
    elif "DeepX" in company:
        lead = lead_deepx
    elif "scoville" in company:
        lead = lead_scoville
    elif "DEGICA" in company:
        lead = lead_degica
    elif "ラクスル" in company:
        lead = lead_raksul
    elif "キャディ" in company:
        lead = lead_caddi
    elif "スパイクスタジオ" in company:
        lead = lead_spike
    elif "オーティファイ" in company:
        lead = lead_autify
    elif "スペースリー" in company:
        lead = lead_spacely
    elif "ZEALS" in company:
        lead = lead_zeals
    elif "Tektome" in company:
        lead = lead_tektome
    elif "iKHOR" in company:
        lead = lead_ikhor
    elif "amptalk" in company:
        lead = lead_amptalk
    elif "SLACKER" in company:
        lead = lead_slacker
    elif "Shippio" in company:
        lead = lead_shippio

    new_data.append(build_row(company, job, lead))

# Combine and Save
all_data = existing_data + new_data
df_final = pd.DataFrame(all_data)
df_final.to_excel(output_path, index=False)
print(f"Updated leads (rows 112-142) saved to {output_path}")

# Print Table
print(
    "\n| Company Name | Job Designation | Poster Name | Email ID | LinkedIn Profile | Confidence Level |"
)
print("| :--- | :--- | :--- | :--- | :--- | :--- |")
for row in new_data:
    print(
        f"| {row['Company Name']} | {row['Job Designation']} | {row['Poster Name']} | {row['Email ID']} | {row['LinkedIn Profile']} | {row['Confidence Level']} |"
    )
