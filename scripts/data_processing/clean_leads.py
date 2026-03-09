import pandas as pd
import numpy as np

# Load the file
input_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Final_Verified_Emails.xlsx"
df = pd.read_excel(input_path)

# Initialize Link Status
df["Link Status"] = "Unverified"

# Keep track of removed people for reporting
removed_people = []


def update_row(index, new_name, new_url, status, reason=None):
    original_name = df.at[index, "Poster Name"]
    if reason and original_name != "Not Found":
        removed_people.append(
            {
                "Row": index + 2,
                "Company": df.at[index, "Company Name"],
                "Original Person": original_name,
                "Reason": reason,
                "New Person": new_name,
            }
        )

    df.at[index, "Poster Name"] = new_name
    df.at[index, "LinkedIn Profile"] = new_url
    df.at[index, "Link Status"] = status
    # Update email if person changed? The user didn't ask explicitly but it's implied.
    # However, I don't have emails for new people readily available without another search.
    # I will clear the old email if the person changed to avoid confusion.
    if original_name != new_name:
        df.at[index, "Extracted Professional Email"] = ""  # Clear old email
        df.at[index, "Email Source/Method"] = "Pending New Search"


# 1. PayPay Securities
paypay_updates = {
    0: (
        "Daiki Sato",
        "https://jp.linkedin.com/in/daiki-sato-6b80aa171",
        "Updated",
        "Not Found",
    ),
    1: (
        "Daiki Sato",
        "https://jp.linkedin.com/in/daiki-sato-6b80aa171",
        "Updated",
        "Person Left/Not Found",
    ),
    2: (
        "Grace Chung",
        "https://www.linkedin.com/in/grace-chung-",
        "Updated",
        "Person Left/Not Found",
    ),
    3: (
        "Daiki Sato",
        "https://jp.linkedin.com/in/daiki-sato-6b80aa171",
        "Updated",
        "Person Left/Not Found",
    ),
    4: (
        "Daiki Sato",
        "https://jp.linkedin.com/in/daiki-sato-6b80aa171",
        "Updated",
        "Person Left/Not Found",
    ),
    5: (
        "Grace Chung",
        "https://www.linkedin.com/in/grace-chung-",
        "Updated",
        "Person Left/Not Found",
    ),
}
for idx, (name, url, status, reason) in paypay_updates.items():
    update_row(idx, name, url, status, reason)

# 2. Mico
mico_updates = {
    6: (
        "Fukuda Masayuki",
        "https://www.linkedin.com/in/真之-福田-0a464422a",
        "Updated",
        "Not Found",
    ),
    7: (
        "Fukuda Masayuki",
        "https://www.linkedin.com/in/真之-福田-0a464422a",
        "Updated",
        "Not Found",
    ),
    8: (
        "Fukuda Masayuki",
        "https://www.linkedin.com/in/真之-福田-0a464422a",
        "Verified",
        None,
    ),  # Was already Fukuda
}
for idx, (name, url, status, reason) in mico_updates.items():
    update_row(idx, name, url, status, reason)

# 3. Treasure Data
td_updates = {
    9: ("Shunsuke K.", "https://jp.linkedin.com/shunsuke-k-99201585", "Verified", None),
    10: (
        "Shunsuke K.",
        "https://jp.linkedin.com/shunsuke-k-99201585",
        "Updated",
        "Person Left (Mio Nakayama)",
    ),
    11: (
        "Shunsuke K.",
        "https://jp.linkedin.com/shunsuke-k-99201585",
        "Updated",
        "Person Left (Mio Nakayama)",
    ),
    12: (
        "Shunsuke K.",
        "https://jp.linkedin.com/shunsuke-k-99201585",
        "Updated",
        "Person Left (Mio Nakayama)",
    ),
    13: (
        "Shunsuke K.",
        "https://jp.linkedin.com/shunsuke-k-99201585",
        "Updated",
        "Person Left (Mio Nakayama)",
    ),
    14: (
        "Shunsuke K.",
        "https://jp.linkedin.com/shunsuke-k-99201585",
        "Updated",
        "Person Left (Mio Nakayama)",
    ),
    15: (
        "Shunsuke K.",
        "https://jp.linkedin.com/shunsuke-k-99201585",
        "Updated",
        "Person Left (Mio Nakayama)",
    ),
    16: (
        "Shunsuke K.",
        "https://jp.linkedin.com/shunsuke-k-99201585",
        "Verified",
        None,
    ),
    17: (
        "Shunsuke K.",
        "https://jp.linkedin.com/shunsuke-k-99201585",
        "Verified",
        None,
    ),
    18: (
        "Shunsuke K.",
        "https://jp.linkedin.com/shunsuke-k-99201585",
        "Verified",
        None,
    ),
    19: (
        "Shunsuke K.",
        "https://jp.linkedin.com/shunsuke-k-99201585",
        "Verified",
        None,
    ),
}
for idx, (name, url, status, reason) in td_updates.items():
    update_row(idx, name, url, status, reason)

# 4. KOMODO
komodo_updates = {
    20: (
        "Kasumi Ishida",
        "https://jp.linkedin.com/in/kasumi-ishida-0415abc",
        "Verified",
        None,
    ),
    21: (
        "Kasumi Ishida",
        "https://jp.linkedin.com/in/kasumi-ishida-0415abc",
        "Verified",
        None,
    ),
}
for idx, (name, url, status, reason) in komodo_updates.items():
    update_row(idx, name, url, status, reason)

# 5. HENNGE
hennge_updates = {
    22: (
        "Aki Ezure",
        "https://jp.linkedin.com/in/aki-ezure-681b7a15a",
        "Verified",
        None,
    ),
    23: (
        "Aki Ezure",
        "https://jp.linkedin.com/in/aki-ezure-681b7a15a",
        "Verified",
        None,
    ),
    24: (
        "Aki Ezure",
        "https://jp.linkedin.com/in/aki-ezure-681b7a15a",
        "Verified",
        None,
    ),
    25: (
        "Aki Ezure",
        "https://jp.linkedin.com/in/aki-ezure-681b7a15a",
        "Verified",
        None,
    ),
    26: (
        "Aki Ezure",
        "https://jp.linkedin.com/in/aki-ezure-681b7a15a",
        "Verified",
        None,
    ),
    27: (
        "Aki Ezure",
        "https://jp.linkedin.com/in/aki-ezure-681b7a15a",
        "Verified",
        None,
    ),
}
for idx, (name, url, status, reason) in hennge_updates.items():
    update_row(idx, name, url, status, reason)

# 6. Money Forward
mf_updates = {
    28: (
        "Keita Fujioka",
        "https://jp.linkedin.com/in/%E6%81%B5%E5%A4%A7-%E8%97%A4%E5%B2%A1-a06a36266",
        "Verified",
        None,
    ),
    29: (
        "Keita Fujioka",
        "https://jp.linkedin.com/in/%E6%81%B5%E5%A4%A7-%E8%97%A4%E5%B2%A1-a06a36266",
        "Verified",
        None,
    ),
    30: (
        "Keiji Kawaguchi",
        "https://www.linkedin.com/in/keiji-kawaguchi-72641a103",
        "Updated",
        "Person Left (Koki Otake)",
    ),
    31: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "Verified",
        None,
    ),
    32: (
        "Rui Yamamoto",
        "https://www.linkedin.com/in/rui-yamamoto-52420467/",
        "Verified",
        None,
    ),
    33: (
        "Rui Yamamoto",
        "https://www.linkedin.com/in/rui-yamamoto-52420467/",
        "Verified",
        None,
    ),
    34: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "Verified",
        None,
    ),
    35: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "Verified",
        None,
    ),
    36: (
        "Keiji Kawaguchi",
        "https://www.linkedin.com/in/keiji-kawaguchi-72641a103",
        "Updated",
        "Person Left (Koki Otake)",
    ),
    37: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "Verified",
        None,
    ),
    38: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "Verified",
        None,
    ),
    39: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "Verified",
        None,
    ),
    40: (
        "Keiji Kawaguchi",
        "https://www.linkedin.com/in/keiji-kawaguchi-72641a103",
        "Updated",
        "Person Left (Koki Otake)",
    ),
    41: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "Verified",
        None,
    ),
    42: (
        "Keiji Kawaguchi",
        "https://www.linkedin.com/in/keiji-kawaguchi-72641a103",
        "Updated",
        "Person Left (Koki Otake)",
    ),
    43: (
        "Keiji Kawaguchi",
        "https://www.linkedin.com/in/keiji-kawaguchi-72641a103",
        "Updated",
        "Person Left (Koki Otake)",
    ),
    44: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "Verified",
        None,
    ),
    45: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "Verified",
        None,
    ),
    46: (
        "Keiji Kawaguchi",
        "https://www.linkedin.com/in/keiji-kawaguchi-72641a103",
        "Updated",
        "Person Left (Koki Otake)",
    ),
    47: (
        "TJ Yanagitsuru",
        "https://jp.linkedin.com/in/tjyanagitsuru",
        "Verified",
        None,
    ),
    48: (
        "Keiji Kawaguchi",
        "https://www.linkedin.com/in/keiji-kawaguchi-72641a103",
        "Updated",
        "Person Left (Koki Otake)",
    ),
    49: (
        "Keiji Kawaguchi",
        "https://www.linkedin.com/in/keiji-kawaguchi-72641a103",
        "Updated",
        "Person Left (Koki Otake)",
    ),
}
for idx, (name, url, status, reason) in mf_updates.items():
    update_row(idx, name, url, status, reason)

# Save to Excel
output_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_1-50_DeepCleaned.xlsx"
df.to_excel(output_path, index=False)

# Print Output
print("### Rows with Removed People (Mismatch/Left Company)")
print("| Row | Company | Original Person | Reason | New Person |")
print("|---|---|---|---|---|")
for item in removed_people:
    print(
        f"| {item['Row']} | {item['Company']} | {item['Original Person']} | {item['Reason']} | {item['New Person']} |"
    )

print("\n### Corrected LinkedIn URLs (First 5 Rows)")
print("| Row | Company | Poster Name | LinkedIn Profile | Link Status |")
print("|---|---|---|---|---|")
for i in range(5):
    row = df.iloc[i]
    print(
        f"| {i + 2} | {row['Company Name']} | {row['Poster Name']} | {row['LinkedIn Profile']} | {row['Link Status']} |"
    )

print("\nFile saved successfully.")
