import pandas as pd

# Load the file
input_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Final_Validated - Sheet1.csv"
df = pd.read_csv(input_path)

# Filter for rows 52-101 (indices 50-99 in 0-indexed dataframe)
# Note: df includes header. Row 2 is index 0. Row 52 is index 50.
batch_df = df.iloc[50:100].copy()

# Initialize Columns
batch_df["Extracted Professional Email"] = ""
batch_df["Email Source/Method"] = ""
batch_df["Link Status"] = "Verified"


# Helper function to update rows
def update_row(index, new_name, new_url, new_email, method, status="Verified"):
    if index in batch_df.index:
        batch_df.at[index, "Poster Name"] = new_name
        batch_df.at[index, "LinkedIn Profile"] = new_url
        batch_df.at[index, "Extracted Professional Email"] = new_email
        batch_df.at[index, "Email Source/Method"] = method
        batch_df.at[index, "Link Status"] = status


# --- Updates based on previous tasks (Corrected Indices) ---

# 1. Money Forward i (Rows 52-59, Indices 50-57)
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

# 2. Givery (Rows 60-61, Indices 58-59)
givery_data = (
    "Yasunao Mori",
    "https://www.linkedin.com/in/yasunao-mori/",
    "recruit@givery.co.jp",
    "Company Recruiting Email (Specific Recruiter Profile Private)",
)
update_row(58, *givery_data)
update_row(59, *givery_data)

# 3. TG Octopus Energy (Row 62, Index 60)
octopus_data = (
    "Octopus Energy Japan Talent Team",
    "https://www.linkedin.com/company/octopus-energy-japan/",
    "careers@octopusenergy.co.jp",
    "Centralized Recruitment Email",
)
update_row(60, *octopus_data)

# 4. Rapyuta Robotics (Rows 63-72, Indices 61-70)
rapyuta_data = (
    "Rapyuta Robotics Careers",
    "https://www.linkedin.com/company/rapyuta-robotics/",
    "careers@rapyuta-robotics.com",
    "Company Careers Email",
)
for i in range(61, 71):
    update_row(i, *rapyuta_data)

# 5. Visual Alpha (Rows 73-74, Indices 71-72)
visual_data = (
    "Visual Alpha Contact",
    "https://www.linkedin.com/company/visual-alpha/",
    "info@visualalpha.com",
    "General Inquiry (Company Status Uncertain)",
)
update_row(71, *visual_data)
update_row(72, *visual_data)

# 6. ExaWizards (Rows 75-84, Indices 73-82)
exa_data = (
    "ExaWizards Recruiting Team",
    "https://www.linkedin.com/company/exawizards/",
    "recruit@exawizards.com",
    "Company Recruiting Email",
)
for i in range(73, 83):
    update_row(i, *exa_data)

# 7. MakeLeaps (Row 85, Index 83)
makeleaps_data = (
    "MakeLeaps Recruiting",
    "https://www.linkedin.com/company/makeleaps/",
    "recruit@makeleaps.com",
    "Company Recruiting Email",
)
update_row(83, *makeleaps_data)

# 8. SQUEEZE (Row 86, Index 84)
squeeze_data = (
    "Azusa Nozaki",
    "https://www.linkedin.com/in/azusa-nozaki/",
    "info@squeeze-inc.co.jp",
    "General Inquiry Email",
)
update_row(84, *squeeze_data)

# 9. LegalOn (Rows 87-90, Indices 85-88)
legalon_data = (
    "LegalOn Recruiting Team",
    "https://www.linkedin.com/company/legalontechnologies-jp/",
    "recruit@legalontech.jp",
    "Company Recruiting Email",
)
for i in range(85, 89):
    update_row(i, *legalon_data)

# 10. Andpad (Row 91, Index 89)
andpad_data = (
    "ANDPAD Recruiting Team",
    "https://www.linkedin.com/company/andpad/",
    "recruit@andpad.co.jp",
    "Company Recruiting Email",
)
update_row(89, *andpad_data)

# 11. AI Robot Association (Rows 92-93, Indices 90-91)
airoa_data = (
    "Tetsuya Ogata",
    "https://jp.linkedin.com/in/tetsuya-ogata-41545594",
    "info@airoa.org",
    "Association Contact Email",
)
update_row(90, *airoa_data)
update_row(91, *airoa_data)

# 12. AlpacaJapan (Rows 94-95, Indices 92-93)
alpaca_data = (
    "Morifumi Yotsumoto",
    "https://jp.linkedin.com/in/morifumi-yotsumoto-4654551",
    "recruit@alpaca.ai",
    "Company Recruiting Email",
)
update_row(92, *alpaca_data)
update_row(93, *alpaca_data)

# 13. Kraken (Rows 96-101, Indices 94-99)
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
# Print sample
for i in range(50, 65):
    if i in batch_df.index:
        row = batch_df.loc[i]
        print(
            f"| {i + 2} | {row['Company Name']} | {row['Poster Name']} | {row['Extracted Professional Email']} | {row['Email Source/Method']} |"
        )
print("...")
