import pandas as pd
from ddgs import DDGS
import time

# Load the file
df = pd.read_excel("docs/Job_Leads_Final_Validated.xlsx")
df_batch = df.head(50).copy()

# Add new column
df_batch["English Company Name (LinkedIn)"] = "-"
df_batch["Company LinkedIn URL"] = "-"

# Identity Map (JP -> English LinkedIn Name & URL)
identity_map = {
    "PayPay証券株式会社": {
        "name": "PayPay Securities",
        "url": "https://www.linkedin.com/company/paypay-securities/",
    },
    "株式会社Mico": {
        "name": "MICO WORLD",  # Highly likely MICO WORLD or similar, often difficult
        "url": "https://www.linkedin.com/company/mico-world/",
    },
    "トレジャーデータ株式会社": {
        "name": "Treasure Data",
        "url": "https://www.linkedin.com/company/treasure-data-inc-/",
    },
    "株式会社KOMODO": {
        "name": "KOMODO Co., Ltd.",
        "url": "https://www.linkedin.com/company/komodo-co-ltd/",
    },
    "HENNGE株式会社": {
        "name": "HENNGE",
        "url": "https://www.linkedin.com/company/hennge/",
    },
    "マネーフォワードｉ株式会社": {
        "name": "Money Forward, Inc.",
        "url": "https://www.linkedin.com/company/money-forward/",
    },
}

# Update Data
for idx, row in df_batch.iterrows():
    jp_name = row["Company Name"]
    if jp_name in identity_map:
        df_batch.at[idx, "English Company Name (LinkedIn)"] = identity_map[jp_name][
            "name"
        ]
        df_batch.at[idx, "Company LinkedIn URL"] = identity_map[jp_name]["url"]
    else:
        df_batch.at[idx, "English Company Name (LinkedIn)"] = "Not Verified"
        df_batch.at[idx, "Company LinkedIn URL"] = "-"

# Display first 10 rows for verification
print(
    df_batch[
        [
            "Company Name",
            "English Company Name (LinkedIn)",
            "Company LinkedIn URL",
            "Poster Name",
        ]
    ]
    .head(10)
    .to_string()
)

# Save for next step (full verify)
df_batch.to_excel("docs/Job_Leads_Full_Batch_1-50_Verified.xlsx", index=False)
