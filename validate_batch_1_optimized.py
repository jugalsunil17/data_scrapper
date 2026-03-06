import pandas as pd
import subprocess
import time
from ddgs import DDGS
import re

# Load the file
df = pd.read_excel("docs/Job_Leads_Extraction.xlsx")
df_batch = df.head(50).copy()

# Caches
mx_cache = {}
footprint_cache = {}


# Helper to check MX records (cached)
def check_mx(domain):
    if domain in mx_cache:
        return mx_cache[domain]
    try:
        # Use dig for speed and reliability on linux/mac
        result = subprocess.run(
            ["dig", "+short", "MX", domain], capture_output=True, text=True
        )
        has_mx = bool(result.stdout.strip())
        mx_cache[domain] = has_mx
        return has_mx
    except Exception:
        mx_cache[domain] = False
        return False


# Helper to search for email footprint (cached)
def check_footprint(email):
    if email in footprint_cache:
        return footprint_cache[email]

    query = f'"{email}"'
    try:
        with DDGS() as ddgs:
            # Quick check, only 1 result needed
            results = list(ddgs.text(query, max_results=1))
            found = bool(results)
            footprint_cache[email] = found
            time.sleep(1.0)  # Respect rate limits
            return found
    except Exception as e:
        print(f"Search error for {email}: {e}")
        footprint_cache[email] = False
        return False


# Process Rows
results = []
for idx, row in df_batch.iterrows():
    company = str(row["Company Name"]).strip()
    name = str(row["Poster Name"]).strip()
    current_email = str(row["Email ID"]).strip()

    # Initialize
    status = "Unverified"
    final_email = current_email

    # Domain Map
    domain_map = {
        "PayPay証券株式会社": "paypay-sec.co.jp",
        "株式会社Mico": "mico-inc.jp",  # Guessing/Need verify
        "トレジャーデータ株式会社": "treasuredata.co.jp",
        "株式会社KOMODO": "komodo.jp",
        "HENNGE株式会社": "hennge.com",
        "マネーフォワードｉ株式会社": "moneyforward.co.jp",
    }

    # Determine Domain
    domain = None
    if "@" in current_email:
        domain = current_email.split("@")[1]
    else:
        # Try to map company to domain
        for k, v in domain_map.items():
            if k in company:
                domain = v
                break

    # Logic
    if current_email != "-" and current_email != "nan" and "@" in current_email:
        # Validate existing
        if check_mx(domain):
            if check_footprint(current_email):
                status = "Verified"
            else:
                status = "Likely/Pattern-Based"
        else:
            status = "Invalid (MX Missing)"

    elif name != "Not Found" and name != "-" and domain:
        # Generate new
        # Clean name: "First Last" -> first.last@domain
        # Handle Japanese chars? Usually our names are English here: "Koki Otake"
        name_parts = re.split(r"\s+", name)
        if len(name_parts) >= 1:
            first = name_parts[0].lower().replace(".", "")
            last = (
                name_parts[-1].lower().replace(".", "") if len(name_parts) > 1 else ""
            )

            # Construct candidate
            candidate = f"{first}.{last}@{domain}" if last else f"{first}@{domain}"

            if check_mx(domain):
                # Search for it
                if check_footprint(candidate):
                    final_email = candidate
                    status = "Verified"
                else:
                    final_email = candidate
                    status = "Likely/Pattern-Based"
            else:
                status = "Invalid (Domain Issue)"
    else:
        status = "Unverified"

    results.append(
        {
            "Company Name": company,
            "Job Designation": row["Job Designation"],
            "Poster Name": name,
            "Email ID": final_email,
            "LinkedIn Profile": row["LinkedIn Profile"],
            "Confidence Level": row["Confidence Level"],
            "Email Status": status,
        }
    )

# Save
df_out = pd.DataFrame(results)
output_file = "docs/Job_Leads_Full_Batch_1-50.xlsx"
df_out.to_excel(output_file, index=False)
print(f"Saved {len(df_out)} rows to {output_file}")
print(
    df_out[["Company Name", "Poster Name", "Email ID", "Email Status"]]
    .head(20)
    .to_string()
)
