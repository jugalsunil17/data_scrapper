import pandas as pd
import subprocess
import re
import time
from ddgs import DDGS

# Load the file
df = pd.read_excel("docs/Job_Leads_Extraction.xlsx")
df_batch = df.head(50).copy()


# Helper to check MX records
def check_mx(domain):
    try:
        result = subprocess.run(
            ["nslookup", "-type=MX", domain], capture_output=True, text=True
        )
        return "mail exchanger" in result.stdout
    except Exception:
        return False


# Helper to search for email footprint
def check_footprint(email):
    query = f'"{email}"'
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=1))
            if results:
                return True
    except Exception:
        pass
    return False


# Function to validate/generate
def validate_email(row):
    company = row["Company Name"]
    name = row["Poster Name"]
    current_email = str(row["Email ID"]).strip()

    # Initialize result
    status = "Unverified"
    final_email = current_email

    # Domain Map (Known or inferred)
    domain_map = {
        "PayPay証券株式会社": "paypay-sec.co.jp",
        "トレジャーデータ株式会社": "treasuredata.co.jp",  # Or treasure-data.com
        "株式会社KOMODO": "komodo.jp",  # Need to verify
        "HENNGE株式会社": "hennge.com",
        "マネーフォワードｉ株式会社": "moneyforward.co.jp",
    }

    # Get domain
    domain = domain_map.get(company)

    # 1. Check existing email
    if current_email != "-" and current_email != "nan" and "@" in current_email:
        domain = current_email.split("@")[1]
        if check_mx(domain):
            if check_footprint(current_email):
                status = "Verified"
            else:
                # If domain is valid and email looks professional, mark as Likely
                status = "Likely/Pattern-Based"
        else:
            status = "Invalid (MX Record Missing)"

    # 2. Try to generate if missing
    elif name != "Not Found" and name != "-" and domain:
        # Generate candidates
        parts = name.split()
        if len(parts) >= 1:
            # Clean name (remove Japanese chars if mixed, though here they are English mostly)
            # Assuming English names like "Shunsuke K." or "Aki Ezure"
            first = parts[0].lower().replace(".", "")
            last = parts[-1].lower().replace(".", "") if len(parts) > 1 else ""

            # Common patterns
            candidates = []
            if last:
                candidates.append(f"{first}.{last}@{domain}")
                candidates.append(f"{first}_{last}@{domain}")
            candidates.append(f"{first}@{domain}")

            # Check candidates
            found_candidate = False
            for email in candidates:
                if check_footprint(email):
                    final_email = email
                    status = "Verified"
                    found_candidate = True
                    break

            if not found_candidate:
                # Assign the most likely pattern if MX exists
                if check_mx(domain):
                    # Money Forward usually first.last
                    if "マネーフォワード" in company and last:
                        final_email = f"{first}.{last}@{domain}"
                        status = "Likely/Pattern-Based"
                    # HENNGE usually first.last
                    elif "HENNGE" in company and last:
                        final_email = f"{first}.{last}@{domain}"
                        status = "Likely/Pattern-Based"
                    # KOMODO
                    elif "KOMODO" in company and last:
                        final_email = f"{first}.{last}@{domain}"
                        status = "Likely/Pattern-Based"
                    # Default
                    elif last:
                        final_email = f"{first}.{last}@{domain}"
                        status = "Likely/Pattern-Based"
                else:
                    status = "Invalid (Domain Issue)"

    if final_email == "-" or final_email == "nan":
        status = "Unverified"

    return final_email, status


# Apply validation
print("Validating emails for first 50 rows...")
new_emails = []
statuses = []

for idx, row in df_batch.iterrows():
    # Only process if we have a name or email
    email, status = validate_email(row)
    new_emails.append(email)
    statuses.append(status)
    time.sleep(0.5)  # Rate limit

df_batch["Email ID"] = new_emails
df_batch["Email Status"] = statuses

# Save result
output_file = "docs/Job_Leads_Full_Batch_1-50.xlsx"
df_batch.to_excel(output_file, index=False)
print(f"Saved verified batch to {output_file}")

# Print summary
print(df_batch[["Company Name", "Poster Name", "Email ID", "Email Status"]].to_string())
