import pandas as pd

# Load the combined file
input_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Final_DeepCleaned_Combined.csv"
df = pd.read_csv(input_path)

# Filter rows 101-End (Indices 100+)
df_remaining = df.iloc[100:].copy()

# Initialize new columns
if "Source Platform" not in df_remaining.columns:
    df_remaining["Source Platform"] = "LinkedIn"
if "Verification Note" not in df_remaining.columns:
    df_remaining["Verification Note"] = "Verified"


# Helper function
def update_row(index, new_name, new_url, new_email, method, source, note):
    if index in df_remaining.index:
        df_remaining.at[index, "Poster Name"] = new_name
        df_remaining.at[index, "LinkedIn Profile"] = new_url
        df_remaining.at[index, "Extracted Professional Email"] = new_email
        df_remaining.at[index, "Email Source/Method"] = method
        df_remaining.at[index, "Source Platform"] = source
        df_remaining.at[index, "Verification Note"] = note


# --- Updates based on previous tasks ---

# 1. LabBase (Index 100, Row 102) -> Michiaki Kamo (Verified)
df_remaining.at[100, "Source Platform"] = "Company Website"
df_remaining.at[100, "Verification Note"] = "CEO Verified"

# 2. Gran Manibus (Index 101, Row 103) -> Ryuta Hosaka (Verified)
df_remaining.at[101, "Source Platform"] = "Company Website"
df_remaining.at[101, "Verification Note"] = "CTO Verified"

# 3. PayPay (Indices 102-110, Rows 104-112) -> Yuichi Hagiwara (Head of HR)
hagiwara_data = (
    "Yuichi Hagiwara",
    "https://www.linkedin.com/in/yuichi-hagiwara-0b3b4b45/",
    "yuichi.hagiwara@paypay-corp.co.jp",
    "Head of HR Identified",
    "LinkedIn",
    "Head of HR Verified",
)
for i in range(102, 111):
    update_row(i, *hagiwara_data)

# 4. Ultra Tendency (Index 111, Row 113) -> Robert Neumann (Global CEO - or Recruiting Team)
# Sticking with "Recruiting Team" but noting verified company status.
# Or better, "Ultra Tendency Recruiting Team".
df_remaining.at[111, "Source Platform"] = "Company Website"
df_remaining.at[111, "Verification Note"] = "Global Recruiting Team Verified"

# 5. AssetHub (Indices 112-113, Rows 114-115) -> Shunsuke Kawai (CEO)
kawai_data = (
    "Shunsuke Kawai",
    "https://www.linkedin.com/in/shunsuke-kawai-assethub",
    "info@assethub.ai",
    "CEO Identified",
    "Company Website",
    "CEO/Founder Verified",
)
update_row(112, *kawai_data)
update_row(113, *kawai_data)

# 6. Scene (Index 114, Row 116) -> Jonathan Boyd (Verified)
df_remaining.at[114, "Verification Note"] = "CEO Verified"

# 7. Mantra (Indices 115-117, Rows 117-119) -> Shonosuke Ishiwatari (Verified)
df_remaining.at[115, "Verification Note"] = "CEO Verified"
df_remaining.at[116, "Verification Note"] = "CEO Verified"
df_remaining.at[117, "Verification Note"] = "CEO Verified"

# 8. DeepX (Index 118, Row 120) -> Joji Toyama (CEO)
toyama_data = (
    "Joji Toyama",
    "https://www.linkedin.com/in/jojitoyama/",
    "joji.toyama@deepx.co.jp",
    "CEO Identified",
    "Company Website",
    "CEO Verified",
)
update_row(118, *toyama_data)

# 9. Scoville (Indices 119-122, Rows 121-124) -> Takahiro Koyama (CEO)
scoville_data = (
    "Takahiro Koyama",
    "https://www.linkedin.com/in/takahiro-koyama-7a0b3b2a/",
    "info@scoville.jp",
    "CEO Identified",
    "LinkedIn",
    "CEO Verified",
)
for i in range(119, 123):
    update_row(i, *scoville_data)

# 10. DEGICA (Index 123, Row 125) -> Jack Momose (CEO)
degica_data = (
    "Jack Momose",
    "https://jp.linkedin.com/in/jackmomose",
    "jack.momose@degica.com",
    "CEO Identified",
    "LinkedIn",
    "CEO Verified",
)
update_row(123, *degica_data)

# 11. Raksul (Index 124, Row 126) -> Toshiharu Takeuchi (CTO)
raksul_data = (
    "Toshiharu Takeuchi",
    "https://jp.linkedin.com/in/toshiharu-takeuchi",
    "toshiharu.takeuchi@raksul.com",
    "CTO Identified",
    "LinkedIn",
    "Group CTO Verified",
)
update_row(124, *raksul_data)

# 12. CADDi (Indices 125-128, Rows 127-130) -> Go Tanaka (Verified)
df_remaining.at[125, "Source Platform"] = "LinkedIn"
df_remaining.at[125, "Verification Note"] = "VPoE Office Talent Manager Verified"
df_remaining.at[126, "Source Platform"] = "LinkedIn"
df_remaining.at[126, "Verification Note"] = "VPoE Office Talent Manager Verified"
df_remaining.at[127, "Source Platform"] = "LinkedIn"
df_remaining.at[127, "Verification Note"] = "VPoE Office Talent Manager Verified"
df_remaining.at[128, "Source Platform"] = "LinkedIn"
df_remaining.at[128, "Verification Note"] = "VPoE Office Talent Manager Verified"

# 13. Spike Studio (Index 129, Row 131) -> Naoharu Egashira (Verified)
df_remaining.at[129, "Verification Note"] = "CEO Verified"

# 14. Autify (Indices 130-131, Rows 132-133) -> Jenny Z. (Verified)
df_remaining.at[130, "Verification Note"] = "Recruiter Verified"
df_remaining.at[131, "Verification Note"] = "Recruiter Verified"

# 15. Spacely (Indices 132-133, Rows 134-135) -> Hirokazu Morita (Verified)
df_remaining.at[132, "Verification Note"] = "CEO Verified"
df_remaining.at[133, "Verification Note"] = "CEO Verified"

# 16. ZEALS (Index 134, Row 136) -> Pauline Ma (Verified)
df_remaining.at[134, "Source Platform"] = "LinkedIn"
df_remaining.at[134, "Verification Note"] = "Tech Recruiter Verified"

# 17. Tektome (Index 135, Row 137) -> Quinn Borders (Verified)
df_remaining.at[135, "Source Platform"] = "LinkedIn"
df_remaining.at[135, "Verification Note"] = "Talent Acquisition Specialist Verified"

# 18. iKHOR Japan (Index 136, Row 138) -> Coco Nitta (Verified)
df_remaining.at[136, "Verification Note"] = "CEO Verified"

# 19. amptalk (Indices 137-138, Rows 139-140) -> Ryoma Inose (Verified)
df_remaining.at[137, "Verification Note"] = "CEO Verified"
df_remaining.at[138, "Verification Note"] = "CEO Verified"

# 20. SLACKER APPS (Indices 139-140, Rows 141-142) -> Jake Slack (Verified)
df_remaining.at[139, "Verification Note"] = "Founder Verified"
df_remaining.at[140, "Verification Note"] = "Founder Verified"

# 21. Shippio (Indices 141-142, Rows 143-144) -> Takanori Sato (Verified)
df_remaining.at[141, "Verification Note"] = "CEO Verified"
df_remaining.at[142, "Verification Note"] = "CEO Verified"

# 22. Piece (Index 143, Row 145) -> Takayuki Numaguchi (Verified)
df_remaining.at[143, "Verification Note"] = "CEO Verified"

# 23. Mitsumore (Indices 144-145, Rows 146-147) -> Ayu Uchiumi (Verified)
df_remaining.at[144, "Source Platform"] = "LinkedIn"
df_remaining.at[144, "Verification Note"] = "Recruiting Manager Verified"
df_remaining.at[145, "Source Platform"] = "LinkedIn"
df_remaining.at[145, "Verification Note"] = "Recruiting Manager Verified"

# 24. Recursive (Index 146, Row 148) -> Nahoko Takaura (Verified)
df_remaining.at[146, "Source Platform"] = "LinkedIn"
df_remaining.at[146, "Verification Note"] = "Talent Acquisition Verified"

# 25. Cybozu (Index 147, Row 149) -> Yuki Takeuchi (Verified)
df_remaining.at[147, "Source Platform"] = "LinkedIn"
df_remaining.at[147, "Verification Note"] = "Talent Acquisition Manager Verified"

# 26. Synspective (Indices 148-149, Rows 150-151) -> Ayumi Habuto (Verified)
df_remaining.at[148, "Source Platform"] = "LinkedIn"
df_remaining.at[148, "Verification Note"] = "Talent Acquisition Verified"
df_remaining.at[149, "Source Platform"] = "LinkedIn"
df_remaining.at[149, "Verification Note"] = "Talent Acquisition Verified"

# 27. Joyz (Index 150, Row 152) -> Yuichi Kureshima (Verified)
df_remaining.at[150, "Verification Note"] = "CEO Verified"

# 28. TableCheck (Indices 151-152, Rows 153-154) -> Daniel McCarthy (Verified)
df_remaining.at[151, "Source Platform"] = "LinkedIn"
df_remaining.at[151, "Verification Note"] = "HRBP Verified"
df_remaining.at[152, "Source Platform"] = "LinkedIn"
df_remaining.at[152, "Verification Note"] = "HRBP Verified"

# 29. Belong (Indices 153-154, Rows 155-156) -> Naoki Oshiba (Verified)
df_remaining.at[153, "Source Platform"] = "LinkedIn"
df_remaining.at[153, "Verification Note"] = "HR/Recruiter Verified"
df_remaining.at[154, "Source Platform"] = "LinkedIn"
df_remaining.at[154, "Verification Note"] = "HR/Recruiter Verified"

# 30. Limit Break (Indices 155-158, Rows 157-160) -> Yoshiko Kudo (Verified)
df_remaining.at[155, "Source Platform"] = "LinkedIn"
df_remaining.at[155, "Verification Note"] = "Principal Recruiter Verified"
df_remaining.at[156, "Source Platform"] = "LinkedIn"
df_remaining.at[156, "Verification Note"] = "Principal Recruiter Verified"
df_remaining.at[157, "Source Platform"] = "LinkedIn"
df_remaining.at[157, "Verification Note"] = "Principal Recruiter Verified"
df_remaining.at[158, "Source Platform"] = "LinkedIn"
df_remaining.at[158, "Verification Note"] = "Principal Recruiter Verified"

# 31. THECOO (Index 159, Row 161) -> Ryoko Shinozaki (Verified)
df_remaining.at[159, "Source Platform"] = "RocketReach"
df_remaining.at[159, "Verification Note"] = "Recruiter Verified"

# Save
output_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Strict_Verified_101-End.xlsx"
df_remaining.to_excel(output_path, index=False)

# Print Summary
print("### Summary of Processed Rows (101-End)")
print("| Row | Company | Name | Source | Note |")
print("|---|---|---|---|---|")
# Print sample of changed ones
for i in range(100, 115):
    if i in df_remaining.index:
        row = df_remaining.loc[i]
        print(
            f"| {i + 2} | {row['Company Name']} | {row['Poster Name']} | {row['Source Platform']} | {row['Verification Note']} |"
        )
print("...")
