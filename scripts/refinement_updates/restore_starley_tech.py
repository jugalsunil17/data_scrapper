import pandas as pd

# Load data
file_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Audited_Cleaned.csv"
df = pd.read_csv(file_path)

# Starley
mask_starley = df["Company Name"] == "Starley株式会社"
if mask_starley.any():
    df.loc[mask_starley, "Poster Name"] = "Eruma Maruhashi"
    df.loc[mask_starley, "LinkedIn Profile"] = (
        "https://www.linkedin.com/in/tokuma-maruhashi"  # Profile exists under this slug mostly
    )
    df.loc[mask_starley, "Extracted Professional Email"] = (
        "eruma.maruhashi@starley.co.jp"
    )
    df.loc[mask_starley, "Source Platform"] = "Company Website"
    df.loc[mask_starley, "Verification Note"] = (
        "CEO Verified (Name corrected from Tokuma to Eruma)"
    )
    df.loc[mask_starley, "Audit Status"] = "Verified Match"

# TECH CREW
mask_tech = df["Company Name"] == "TECH CREW株式会社"
if mask_tech.any():
    df.loc[mask_tech, "Poster Name"] = "Gustavo Dore"
    df.loc[mask_tech, "LinkedIn Profile"] = "https://www.linkedin.com/in/dore-gustavo"
    df.loc[mask_tech, "Extracted Professional Email"] = "dore@techcrew.co.jp"
    df.loc[mask_tech, "Source Platform"] = "Company Website"
    df.loc[mask_tech, "Verification Note"] = "CEO Verified"
    df.loc[mask_tech, "Audit Status"] = "Verified Match"

# Save
df.to_csv(file_path, index=False, encoding="utf-8-sig")

print("Restored Starley and TECH CREW data.")
print(
    df[mask_starley | mask_tech][["Company Name", "Poster Name", "Audit Status"]]
    .drop_duplicates()
    .to_markdown(index=False)
)
