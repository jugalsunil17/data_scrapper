import pandas as pd
import subprocess
import time
from ddgs import DDGS
import re

# Load the full file
input_file = "docs/Job_Leads_Extraction.xlsx"
df = pd.read_excel(input_file)

# Caches
mx_cache = {}
footprint_cache = {}

# Regex for strict email validation
email_pattern = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

# Extended Domain Map
domain_map = {
    "PayPay証券株式会社": "paypay-sec.co.jp",
    "株式会社Mico": "mico-inc.jp",
    "トレジャーデータ株式会社": "treasuredata.co.jp",
    "株式会社KOMODO": "komodo.jp",
    "HENNGE株式会社": "hennge.com",
    "マネーフォワードｉ株式会社": "moneyforward.co.jp",
    "株式会社ギブリー": "givery.co.jp",
    "TGオクトパスエナジー株式会社": "octopus.energy",
    "ラピュタロボティクス株式会社": "rapyuta-robotics.com",
    "Visual Alpha株式会社": "visualalpha.com",
    "株式会社エクサウィザーズ": "exawizards.com",
    "メイクリープス株式会社": "makeleaps.com",
    "株式会社SQUEEZE": "squeeze-inc.co.jp",
    "株式会社LegalOn Technologies": "legalontech.jp",
    "株式会社アンドパッド": "andpad.co.jp",
    "一般社団法人AIロボット協会": "airobot.or.jp",  # Assumption
    "AlpacaJapan株式会社": "alpaca.ai",
    "Kraken Technologies Japan合同": "kraken.tech",
    "株式会社LabBase": "labbase.co.jp",
    "株式会社Gran Manibus": "granmanibus.com",
    "PayPay株式会社": "paypay.ne.jp",
    "Ultra Tendency Japan 株式会社": "ultratendency.com",
    "AssetHub Inc.": "assethub.ai",
    "Scene株式会社": "scene.health",  # Based on CEO search
    "Mantra株式会社": "mantra.co.jp",
    "株式会社DeepX": "deepx.co.jp",
    "株式会社scoville": "scoville.jp",
    "株式会社ＤＥＧＩＣＡ": "degica.com",
    "ラクスル株式会社": "raksul.com",
    "キャディ株式会社": "caddi.com",
    "株式会社スパイクスタジオ": "spike-studio.co.jp",
    "オーティファイ株式会社": "autify.com",
    "株式会社スペースリー": "spacely.co.jp",
    "株式会社ZEALS": "zeals.ai",
    "Tektome株式会社": "tektome.com",
    "iKHOR Japan 合同会社": "ikhor.com",
    "amptalk株式会社": "amptalk.co.jp",
    "SLACKER APPS株式会社": "slackerapps.com",
    "株式会社Shippio": "shippio.io",
    "Piece": "piece.inc",
    "株式会社ミツモア": "mitsucari.com",
    "株式会社Recursive": "recursive.ai",
    "サイボウズ株式会社": "cybozu.co.jp",
    "株式会社Synspective": "synspective.com",
    "ジョイズ株式会社": "joyz.co.jp",
    "株式会社TableCheck": "tablecheck.com",
    "株式会社Belong": "belong.co.jp",
    "Limit Break": "limitbreak.com",
    "THECOO株式会社": "thecoo.co.jp",
    "Wovn Technologies株式会社": "wovn.io",
    "lowiro japan株式会社": "lowiro.com",
    "PayPayカード株式会社": "paypay-card.co.jp",
    "合同会社Lunaris": "teamlunaris.com",
    "Starley株式会社": "starley.co.jp",
    "Way Equity Partners株式会社": "wayequity.co",
    "株式会社REGALI": "regali.co.jp",
    "TECH CREW株式会社": "techcrew.jp",
    "monoya株式会社": "monoya.co.jp",
}


def check_mx(domain):
    if not domain:
        return False
    if domain in mx_cache:
        return mx_cache[domain]
    try:
        result = subprocess.run(
            ["dig", "+short", "MX", domain], capture_output=True, text=True
        )
        has_mx = bool(result.stdout.strip())
        mx_cache[domain] = has_mx
        return has_mx
    except Exception:
        mx_cache[domain] = False
        return False


def check_footprint(email):
    if not email:
        return False
    if email in footprint_cache:
        return footprint_cache[email]

    query = f'"{email}"'
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=1))
            found = bool(results)
            footprint_cache[email] = found
            time.sleep(1.0)  # Rate limit
            return found
    except Exception as e:
        print(f"Search error for {email}: {e}")
        footprint_cache[email] = False
        return False


# Process all rows
validated_data = []

print(f"Starting validation for {len(df)} rows...")

for idx, row in df.iterrows():
    company = str(row["Company Name"]).strip()
    name = str(row["Poster Name"]).strip()
    current_email = str(row["Email ID"]).strip()

    final_email = "-"
    status = "Unverified"

    # 1. Determine Domain
    domain = None
    if "@" in current_email and current_email != "-" and current_email != "nan":
        domain = current_email.split("@")[1]
    else:
        # Try to map
        for k, v in domain_map.items():
            if k in company:
                domain = v
                break

    # 2. Candidate Generation & Verification
    candidate = None

    # Check existing first
    if current_email != "-" and current_email != "nan" and "@" in current_email:
        candidate = current_email

    # If no existing email, try to generate ONE likely candidate based on name
    elif (
        name != "Not Found" and name != "-" and domain and "Recruiting Team" not in name
    ):
        # Simple heuristics for English/Romanized names
        parts = re.split(r"\s+", name)
        if len(parts) >= 1:
            first = parts[0].lower().replace(".", "")
            last = parts[-1].lower().replace(".", "") if len(parts) > 1 else ""

            # Pattern selection based on common Japanese tech company patterns
            # Often first.last@ or first@
            if last:
                candidate = f"{first}.{last}@{domain}"
            else:
                candidate = f"{first}@{domain}"

    # 3. Strict Verification
    if candidate:
        # Clean candidate
        candidate = candidate.strip()

        # Check syntax
        if email_pattern.match(candidate):
            # Check MX
            if check_mx(domain):
                # Check Footprint
                if check_footprint(candidate):
                    final_email = candidate
                    status = "Verified"
                else:
                    # Logic for "Likely" -> User said REMOVE invalid ones.
                    # But if we generated it and it has MX, it's "Likely".
                    # User instruction: "keep emails only for the verified and accurate ones"
                    # This implies we should drop "Likely" unless we are very sure.
                    # Previous step kept "Verified" and dropped "Likely".
                    # I will check if I can find a "Verified" one.

                    # Exception: Some we confirmed in previous steps manually (like haruka@) were Verified.
                    # If I can't verify via search, I will NOT keep it in the final "Clean" output
                    # to strictly follow "verified and accurate".
                    final_email = "-"
                    status = "Unverified (Footprint Missing)"
            else:
                status = "Invalid (MX Missing)"
        else:
            status = "Invalid Syntax"

    validated_data.append(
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

    if idx % 10 == 0:
        print(f"Processed {idx}/{len(df)} rows...")

# Save result
df_final = pd.DataFrame(validated_data)
output_file = "docs/Job_Leads_Final_Validated.xlsx"
df_final.to_excel(output_file, index=False)
print(f"Validation complete. Saved strictly verified leads to {output_file}")
print(df_final[df_final["Email Status"] == "Verified"].head(10).to_string())
