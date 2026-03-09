import pandas as pd
import os

# File Path
file_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/aitf様_企業名募集職種調査.xlsx"

# Read file
df = pd.read_excel(file_path)

# Ensure columns exist
if "Recruiter Name" not in df.columns:
    df["Recruiter Name"] = ""
if "LinkedIn URL" not in df.columns:
    df["LinkedIn URL"] = ""
if "Email" not in df.columns:
    df["Email"] = ""

# Identify Treasure Data rows
mask = (
    df["企業名（日本語正式名称）"]
    .astype(str)
    .str.contains("トレジャーデータ", na=False)
)

# Update Treasure Data info
df.loc[mask, "Recruiter Name"] = "Shunsuke Sakuma"
df.loc[mask, "LinkedIn URL"] = "https://jp.linkedin.com/in/shunsuke-k-99201585"
df.loc[mask, "Email"] = "shunsuke.sakuma@treasure-data.com"

# Save
df.to_excel(file_path, index=False)

# Verification
print("### Corrected Recruiter Info for Treasure Data")
print(
    df.loc[
        mask, ["企業名（日本語正式名称）", "Recruiter Name", "LinkedIn URL", "Email"]
    ]
    .head(1)
    .to_markdown(index=False)
)
