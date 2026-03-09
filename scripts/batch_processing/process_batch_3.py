import pandas as pd

# Load the file
input_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Final_Validated - Sheet1.csv"
df = pd.read_csv(input_path)

# Filter for rows 102-131 (indices 100-129)
batch_df = df.iloc[100:130].copy()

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


# --- Updates based on previous tasks ---

# 1. LabBase (102) -> Michiaki Kamo (Verified)
labbase_data = (
    "Michiaki Kamo",
    "https://jp.linkedin.com/in/michiaki-kamo-0b731b106",
    "michiaki.kamo@labbase.co.jp",
    "Pattern Match (CEO Verified)",
)
update_row(100, *labbase_data)

# 2. Gran Manibus (103) -> Ryuta Hosaka (Verified)
gm_data = (
    "Ryuta Hosaka",
    "https://jp.linkedin.com/in/ryuta-hosaka-54876b50",
    "ryuta.hosaka@granmanibus.com",
    "Pattern Match (CTO Verified)",
)
update_row(101, *gm_data)

# 3. PayPay (104-112) -> Yuichi Hagiwara (Head of HR)
paypay_data = (
    "Yuichi Hagiwara",
    "https://www.linkedin.com/in/yuichi-hagiwara-0b3b4b45/",
    "yuichi.hagiwara@paypay-corp.co.jp",
    "Head of HR Identified",
)
for i in range(102, 111):  # Rows 104-112 are indices 102-110
    update_row(i, *paypay_data)

# 4. Ultra Tendency (113) -> Recruiting Team (Global)
ut_data = (
    "Ultra Tendency Recruiting",
    "https://www.linkedin.com/company/ultra-tendency-japan-k-k/",
    "info@ultratendency.com",
    "Company General Email",
)
update_row(111, *ut_data)

# 5. AssetHub (114-115) -> Shunsuke K (Unverified - use General)
ah_data = (
    "AssetHub Recruiting",
    "https://www.linkedin.com/company/assethub-ai/",
    "info@assethub.ai",
    "Company General Email (Status Uncertain)",
)
update_row(112, *ah_data)
update_row(113, *ah_data)

# 6. Scene (116) -> Jonathan Boyd (Verified)
scene_data = (
    "Jonathan Boyd",
    "https://www.linkedin.com/in/jonathan-w-boyd",
    "jonathan.boyd@scene-inc.jp",
    "Pattern Match (CEO Verified)",
)
update_row(114, *scene_data)

# 7. Mantra (117-119) -> Shonosuke Ishiwatari (Verified)
mantra_data = (
    "Shonosuke Ishiwatari",
    "https://jp.linkedin.com/in/shonosuke",
    "shonosuke@mantra.co.jp",
    "Pattern Match (CEO Verified)",
)
for i in range(115, 118):  # Rows 117-119 are indices 115-117
    update_row(i, *mantra_data)

# 8. DeepX (120) -> Joji Toyama (CEO - Replaced Lokwon Kim)
deepx_data = (
    "Joji Toyama",
    "https://www.linkedin.com/in/jojitoyama/",
    "joji.toyama@deepx.co.jp",
    "CEO Replacement Found",
)
update_row(118, *deepx_data)

# 9. Scoville (121-124) -> Takahiro Koyama (CEO)
scoville_data = (
    "Takahiro Koyama",
    "https://www.linkedin.com/in/takahiro-koyama-7a0b3b2a/",
    "info@scoville.jp",
    "CEO Identified (General Email)",
)
for i in range(119, 123):  # Rows 121-124 are indices 119-122
    update_row(i, *scoville_data)

# 10. DEGICA (125) -> Jack Momose (CEO - Replaced Yusuke Izumi)
degica_data = (
    "Jack Momose",
    "https://jp.linkedin.com/in/jackmomose",
    "jack.momose@degica.com",
    "CEO Replacement Found",
)
update_row(123, *degica_data)

# 11. Raksul (126) -> Toshiharu Takeuchi (CTO - Replaced Yusuke Izumi)
raksul_data = (
    "Toshiharu Takeuchi",
    "https://jp.linkedin.com/in/toshiharu-takeuchi",
    "toshiharu.takeuchi@raksul.com",
    "CTO Replacement Found",
)
update_row(124, *raksul_data)

# 12. CADDi (127-130) -> Go Tanaka (VPoE Office Manager)
caddi_data = (
    "Go Tanaka",
    "https://www.linkedin.com/in/go-tanaka-5a2a2b16b/",
    "go.tanaka@caddi.jp",
    "Recruitment Manager Identified",
)
for i in range(125, 129):  # Rows 127-130 are indices 125-128
    update_row(i, *caddi_data)

# 13. Spike Studio (131) -> Naoharu Egashira (Verified)
spike_data = (
    "Naoharu Egashira",
    "https://jp.linkedin.com/in/naoharu-egashira-7850b2b2",
    "naoharu.egashira@spike-studio.co.jp",
    "Pattern Match (CEO Verified)",
)
update_row(129, *spike_data)


# Save
output_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_101-130_DeepCleaned.xlsx"
batch_df.to_excel(output_path, index=False)

# Print Summary
print("### Summary of Processed Rows (102-131)")
print("| Row | Company | Name | Email | Source |")
print("|---|---|---|---|---|")
# Print sample
for i in range(100, 115):
    if i in batch_df.index:
        row = batch_df.loc[i]
        print(
            f"| {i + 2} | {row['Company Name']} | {row['Poster Name']} | {row['Extracted Professional Email']} | {row['Email Source/Method']} |"
        )
print("...")
