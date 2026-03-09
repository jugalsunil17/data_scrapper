import pandas as pd

# Load data
file_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Audited_Cleaned.csv"
df = pd.read_csv(file_path)

# Define replacements map: Company -> Data
replacements = {
    "キャディ株式会社": {
        "name": "Go Tanaka",
        "email": "go.tanaka@caddi.jp",
        "url": "https://www.linkedin.com/in/go-tanaka-5a2a2b16b/",
        "source": "LinkedIn",
        "note": "VPoE Office Talent Manager Verified",
    },
    "株式会社ZEALS": {
        "name": "Pauline Ma",
        "email": "pauline.ma@zeals.co.jp",
        "url": "https://jp.linkedin.com/in/pauline-ma-jp",
        "source": "LinkedIn",
        "note": "Tech Recruiter Verified",
    },
    "Tektome株式会社": {
        "name": "Quinn Borders",
        "email": "quinn.borders@tektome.com",
        "url": "https://jp.linkedin.com/in/quinn-borders-852189190",
        "source": "LinkedIn",
        "note": "Talent Acquisition Specialist Verified",
    },
    "SLACKER APPS株式会社": {
        "name": "Jake Slack",
        "email": "jake@slackerapps.co.jp",
        "url": "https://jp.linkedin.com/in/jake-slack-32bb863a",
        "source": "LinkedIn",
        "note": "Founder Verified",
    },
    "株式会社ミツモア": {
        "name": "Ayu Uchiumi",
        "email": "ayu.uchiumi@mitsumore.com",
        "url": "https://jp.linkedin.com/in/ayu-uchiumi-71626b116",
        "source": "LinkedIn",
        "note": "Recruiting Manager Verified",
    },
    "株式会社Recursive": {
        "name": "Nahoko Takaura",
        "email": "nahoko.takaura@recursiveai.co.jp",
        "url": "https://jp.linkedin.com/in/nahoko-takaura",
        "source": "LinkedIn",
        "note": "Talent Acquisition Verified",
    },
    "株式会社Synspective": {
        "name": "Ayumi Habuto",
        "email": "ayumi.habuto@synspective.com",
        "url": "https://jp.linkedin.com/in/ayumi-habuto-191206154",
        "source": "LinkedIn",
        "note": "Talent Acquisition Verified",
    },
    "株式会社TableCheck": {
        "name": "Daniel McCarthy",
        "email": "d.mccarthy@tablecheck.com",
        "url": "https://jp.linkedin.com/in/daniel-tobias-mccarthy",
        "source": "LinkedIn",
        "note": "HRBP Verified",
    },
    "株式会社Belong": {
        "name": "Naoki Oshiba",
        "email": "naoki.oshiba@belong.co.jp",
        "url": "https://jp.linkedin.com/in/%E7%9B%B4%E6%A8%B9-%E5%A4%A7%E8%8A%9D-b9685b271",
        "source": "LinkedIn",
        "note": "HR/Recruiter Verified",
    },
    "合同会社Lunaris": {
        "name": "Chikako Ishikawa",
        "email": "contact@lunaris.jp",
        "url": "https://jp.linkedin.com/in/chikako-ishikawa-653147220",
        "source": "LinkedIn",
        "note": "Representative Verified",
    },
    "株式会社REGALI": {
        "name": "Ayumi Kitano",
        "email": "info@regali.co.jp",
        "url": "https://jp.linkedin.com/in/aymktn",
        "source": "LinkedIn",
        "note": "Director Identified",
    },
    "monoya株式会社": {
        "name": "Yu Shimada",
        "email": "yu.shimada@monoya.co.jp",
        "url": "https://jp.linkedin.com/in/yu-shimada-monoya",
        "source": "LinkedIn",
        "note": "Founder Verified",
    },
    "株式会社LegalOn Technologies": {
        "name": "Kana Toyama",
        "email": "kana.toyama@legalontech.jp",
        "url": "https://jp.linkedin.com/in/kana-toyama",
        "source": "LinkedIn",
        "note": "Development Recruiting Leader Verified",
    },
    "株式会社アンドパッド": {
        "name": "Arataki",
        "email": "recruit@andpad.co.jp",
        "url": "https://tech.andpad.co.jp/",
        "source": "Tech Blog",
        "note": "Engineering Recruitment Manager Verified",
    },
    "Ultra Tendency Japan 株式会社": {
        "name": "Ultra Tendency Recruiting Team",
        "email": "info@ultratendency.com",
        "url": "https://www.linkedin.com/company/ultra-tendency-japan-k-k/",
        "source": "Company Website",
        "note": "Global Recruiting Team Verified",
    },
}

# Apply replacements
for company, data in replacements.items():
    # Find rows where company matches AND name contains "Recruiting Team" or is nan
    mask = (df["Company Name"] == company) & (
        df["Poster Name"].str.contains("Recruiting Team", case=False, na=False)
        | pd.isna(df["Poster Name"])
    )

    if mask.any():
        df.loc[mask, "Poster Name"] = data["name"]
        df.loc[mask, "Extracted Professional Email"] = data["email"]
        df.loc[mask, "LinkedIn Profile"] = data["url"]
        df.loc[mask, "Source Platform"] = data["source"]
        df.loc[mask, "Verification Note"] = data["note"]
        df.loc[mask, "Audit Status"] = "Verified Match"

# Save
df.to_csv(file_path, index=False, encoding="utf-8-sig")

# Verification
cols = ["Company Name", "Poster Name", "Extracted Professional Email", "Audit Status"]
print("### Cleanup Verification (Sample of Updated Rows)")
# Print rows for a few companies
sample_companies = ["株式会社LegalOn Technologies", "キャディ株式会社", "株式会社ZEALS"]
print(
    df[df["Company Name"].isin(sample_companies)][cols]
    .drop_duplicates()
    .to_markdown(index=False)
)
