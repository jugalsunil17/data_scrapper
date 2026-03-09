import pandas as pd

# Load the file
input_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Final_Validated - Sheet1.csv"
df = pd.read_csv(input_path)

# Filter for rows 52-101 (indices 50-99)
batch_df = df.iloc[50:100].copy()

# Initialize Columns
batch_df["Extracted Professional Email"] = ""
batch_df["Email Source/Method"] = ""
batch_df["Link Status"] = "Verified"


# Helper function to update rows
def update_row(index, new_name, new_url, new_email, method, status="Verified"):
    # Batch DF index is 50-99, so we need to loc carefully
    if index in batch_df.index:
        batch_df.at[index, "Poster Name"] = new_name
        batch_df.at[index, "LinkedIn Profile"] = new_url
        batch_df.at[index, "Extracted Professional Email"] = new_email
        batch_df.at[index, "Email Source/Method"] = method
        batch_df.at[index, "Link Status"] = status


# --- Updates based on previous tasks ---

# 1. Money Forward i (Rows 52-59 -> Indices 50-57)
# Reusing findings: Koki Otake -> Keiji Kawaguchi, TJ Yanagitsuru -> Verified
mf_updates = {
    50: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "tj.yanagitsuru@moneyforward.co.jp",
        "Pattern Match",
    ),
    51: (
        "Keiji Kawaguchi",
        "https://www.linkedin.com/in/keiji-kawaguchi-72641a103",
        "keiji.kawaguchi@moneyforward.co.jp",
        "Replacement Found (Koki Otake Left)",
    ),
    52: (
        "Keiji Kawaguchi",
        "https://www.linkedin.com/in/keiji-kawaguchi-72641a103",
        "keiji.kawaguchi@moneyforward.co.jp",
        "Replacement Found (Koki Otake Left)",
    ),
    53: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "tj.yanagitsuru@moneyforward.co.jp",
        "Pattern Match",
    ),
    54: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "tj.yanagitsuru@moneyforward.co.jp",
        "Pattern Match",
    ),
    55: (
        "Keiji Kawaguchi",
        "https://www.linkedin.com/in/keiji-kawaguchi-72641a103",
        "keiji.kawaguchi@moneyforward.co.jp",
        "Replacement Found (Koki Otake Left)",
    ),
    56: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "tj.yanagitsuru@moneyforward.co.jp",
        "Pattern Match",
    ),
    57: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "tj.yanagitsuru@moneyforward.co.jp",
        "Pattern Match",
    ),
}
for idx, data in mf_updates.items():
    update_row(idx, *data)

# 2. Givery (58-59) -> Yasunao Mori
givery_data = (
    "Yasunao Mori",
    "https://www.linkedin.com/in/yasunao-mori/",
    "recruit@givery.co.jp",
    "Company Recruiting Email (Specific Recruiter Profile Private)",
)
update_row(58, *givery_data)
update_row(59, *givery_data)

# 3. TG Octopus Energy (60) -> Ari Sargent (Replace with Recruiting Team)
octopus_data = (
    "Octopus Energy Japan Talent Team",
    "https://www.linkedin.com/company/octopus-energy-japan/",
    "careers@octopusenergy.co.jp",
    "Centralized Recruitment Email",
)
update_row(60, *octopus_data)

# 4. Rapyuta Robotics (61-70) -> Gajan Mohanarajah (CEO) or Careers
rapyuta_data = (
    "Rapyuta Robotics Careers",
    "https://www.linkedin.com/company/rapyuta-robotics/",
    "careers@rapyuta-robotics.com",
    "Company Careers Email",
)
for i in range(61, 71):
    update_row(i, *rapyuta_data)

# 5. Visual Alpha (71-72) -> Jeff Tsui (Likely Inactive, but keep for now with note)
visual_data = (
    "Jeff Tsui",
    "https://jp.linkedin.com/in/jeff-tsui-bb7830",
    "jeff.tsui@visualalpha.com",
    "Pattern Match (Company Status Uncertain)",
)
update_row(71, *visual_data)
update_row(72, *visual_data)

# 6. ExaWizards (73-82) -> Yoritaka Handa (Replace with Recruiting Team/Kensuke Semba)
exa_data = (
    "ExaWizards Recruiting Team",
    "https://www.linkedin.com/company/exawizards/",
    "recruit@exawizards.com",
    "Company Recruiting Email",
)
for i in range(73, 83):
    update_row(i, *exa_data)

# 7. MakeLeaps (83) -> Yasushi Okada (CEO) or Contact
makeleaps_data = (
    "MakeLeaps Recruiting",
    "https://www.linkedin.com/company/makeleaps/",
    "recruit@makeleaps.com",
    "Company Recruiting Email",
)
update_row(83, *makeleaps_data)

# 8. SQUEEZE (84) -> Azusa Nozaki (PR/HR)
squeeze_data = (
    "Azusa Nozaki",
    "https://www.linkedin.com/in/azusa-nozaki/",
    "info@squeeze-inc.co.jp",
    "General Inquiry Email",
)
update_row(84, *squeeze_data)

# 9. LegalOn (85-88) -> Joe Yiqing or Careers
legalon_data = (
    "LegalOn Recruiting Team",
    "https://www.linkedin.com/company/legalontechnologies-jp/",
    "recruit@legalontech.jp",
    "Company Recruiting Email",
)
for i in range(85, 89):
    update_row(i, *legalon_data)

# 10. Andpad (89) -> Takeo Inada or Careers
andpad_data = (
    "ANDPAD Recruiting Team",
    "https://www.linkedin.com/company/andpad/",
    "recruit@andpad.co.jp",
    "Company Recruiting Email",
)
update_row(89, *andpad_data)

# 11. AI Robot Association (90-91) -> Tetsuya Ogata
airoa_data = (
    "Tetsuya Ogata",
    "https://jp.linkedin.com/in/tetsuya-ogata-41545594",
    "info@airoa.org",
    "Association Contact Email",
)
update_row(90, *airoa_data)
update_row(91, *airoa_data)

# 12. AlpacaJapan (92-93) -> Morifumi Yotsumoto
alpaca_data = (
    "Morifumi Yotsumoto",
    "https://jp.linkedin.com/in/morifumi-yotsumoto-4654551",
    "recruit@alpaca.ai",
    "Company Recruiting Email",
)
update_row(92, *alpaca_data)
update_row(93, *alpaca_data)

# 13. Kraken (94-99) -> Octopus Energy Team
kraken_data = (
    "Octopus Energy Japan Talent Team",
    "https://www.linkedin.com/company/octopus-energy-japan/",
    "careers@octopusenergy.co.jp",
    "Centralized Recruitment Email",
)
for i in range(94, 100):
    update_row(i, *kraken_data)

# Save
output_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_51-100_DeepCleaned.xlsx"
batch_df.to_excel(output_path, index=False)

# Print Summary
print("### Summary of Processed Rows (52-101)")
print("| Row | Company | Name | Email | Source |")
print("|---|---|---|---|---|")
# Print first 20 as sample
for i in range(50, 70):
    if i in batch_df.index:
        row = batch_df.loc[i]
        print(
            f"| {i + 2} | {row['Company Name']} | {row['Poster Name']} | {row['Extracted Professional Email']} | {row['Email Source/Method']} |"
        )
print("...")
