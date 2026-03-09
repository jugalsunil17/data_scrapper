import csv
import sys
from openpyxl import Workbook
from openpyxl.utils import get_column_letter

CSV_FILE = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Consolidated_Master.csv"
XLSX_FILE = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Consolidated_Master.xlsx"

# Data provided
leads_to_update = [
    {
        "Company": "HENNGE株式会社",
        "Lead Name": "Aki Ezure",
        "Email": "aki.ezure@hennge.com",
        "Role": "Recruiter / HRBP",
        "LinkedIn": "https://jp.linkedin.com/in/aki-ezure-681b7a15a",
        "Context": "Verified via LinkedIn",
        "Status": "High Confidence / Signal Verified",
    },
    {
        "Company": "Limit Break",
        "Lead Name": "Yoshiko Kudo",
        "Email": "yoshiko.kudo@limitbreak.com",
        "Role": "Tech Lead",
        "LinkedIn": "https://jp.linkedin.com/in/yoshiko-kudo-603161b",
        "Context": "Verified Tech Lead",
        "Status": "High Confidence / Signal Verified",
    },
    {
        "Company": "Mantra株式会社",
        "Lead Name": "Shonosuke Ishiwatari",
        "Email": "shonosuke@mantra.co.jp",
        "Role": "Backend / Researcher",
        "LinkedIn": "https://jp.linkedin.com/in/shonosuke",
        "Context": "Verified Backend/Researcher",
        "Status": "High Confidence / Signal Verified",
    },
    {
        "Company": "PayPay株式会社",
        "Lead Name": "Yuichi Hagiwara",
        "Email": "yuichi.hagiwara@paypay-corp.co.jp",
        "Role": "Head of HR",
        "LinkedIn": "https://www.linkedin.com/in/yuichi-hagiwara-0b3b4b45/",
        "Context": "Head of HR Verified",
        "Status": "High Confidence / Signal Verified",
    },
    {
        "Company": "Kraken Technologies Japan合同",
        "Lead Name": "Jos Vennik",
        "Email": "jos.vennik@octopus.energy",
        "Role": "Lead Engineer",
        "LinkedIn": "https://www.tokyodev.com/companies/kraken/interviews/jos-vennik",
        "Context": "Pattern: jos.vennik@octopus.energy",
        "Status": "High Confidence / Signal Verified",
    },
    {
        "Company": "AlpacaJapan株式会社",
        "Lead Name": "Morifumi Yotsumoto",
        "Email": "",
        "Role": "Talent Specialist",
        "LinkedIn": "https://jp.linkedin.com/in/morifumi-yotsumoto-4654551",
        "Context": "Email Pending",
        "Status": "High Confidence / Signal Verified",
    },
]


def load_csv(filepath):
    data = []
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append(row)
    return data, reader.fieldnames


def main():
    try:
        # Load existing data
        print("Loading existing CSV...")
        existing_leads, fieldnames = load_csv(CSV_FILE)

        # Prepare for update
        updated_leads = list(existing_leads)
        signals_sheet_data = []

        # We will assume unique key is Company Name + Lead Name if possible,
        # or just Company Name to update existing row if Lead Name matches closely or is empty.
        # But here we have specific lead names.

        # Helper to find index
        def find_lead_index(company, lead_name):
            for i, lead in enumerate(updated_leads):
                if (
                    lead.get("Company Name") == company
                    and lead.get("Poster Name") == lead_name
                ):
                    return i
            # Try just company match if lead name is generic or empty in CSV
            for i, lead in enumerate(updated_leads):
                if lead.get("Company Name") == company:
                    return i
            return -1

        # Process updates
        for new_lead in leads_to_update:
            idx = find_lead_index(new_lead["Company"], new_lead["Lead Name"])

            lead_data = {
                "Company Name": new_lead["Company"],
                "Poster Name": new_lead["Lead Name"],
                "Job Designation": new_lead["Role"],
                "LinkedIn Profile": new_lead["LinkedIn"],
                "Extracted Professional Email": new_lead["Email"],
                "Source Platform": "Signal Verified",
                "Verification Note": new_lead["Context"],
                "Audit Status": new_lead["Status"],
                "Confidence Level": "High",
            }

            if idx != -1:
                # Update existing
                print(f"Updating existing lead for {new_lead['Company']}")
                # Only update fields that are present in new_lead and not empty
                # Actually, the user wants us to update specifically these fields.
                # Use the new lead data, but keep other fields if any exist and aren't overwritten?
                # The CSV structure is simple, let's just update the keys we have.
                updated_leads[idx].update(lead_data)
            else:
                # Append new
                print(f"Appending new lead for {new_lead['Company']}")
                updated_leads.append(lead_data)

            # Prepare data for Activity_Signals sheet
            signals_sheet_data.append(
                {
                    "Company": new_lead["Company"],
                    "Lead Name": new_lead["Lead Name"],
                    "Role": new_lead["Role"],
                    "Email": new_lead["Email"] if new_lead["Email"] else "Pending",
                    "Source Link": new_lead["LinkedIn"],
                    "Context": new_lead["Context"],
                    "Status": new_lead["Status"],
                }
            )

        # Create Excel Workbook
        wb = Workbook()

        # Sheet 1: Master List
        ws1 = wb.active
        ws1.title = "Master_List"

        # Headers for Master List
        # Use existing fieldnames if available, else standard ones
        master_headers = (
            fieldnames
            if fieldnames
            else [
                "Company Name",
                "Poster Name",
                "Job Designation",
                "LinkedIn Profile",
                "Extracted Professional Email",
                "Source Platform",
                "Verification Note",
                "Audit Status",
                "Confidence Level",
            ]
        )
        ws1.append(master_headers)

        for lead in updated_leads:
            row = [lead.get(h, "") for h in master_headers]
            ws1.append(row)

        # Sheet 2: Activity_Signals
        ws2 = wb.create_sheet(title="Activity_Signals")
        signals_headers = [
            "Company",
            "Lead Name",
            "Role",
            "Email",
            "Source Link",
            "Context",
            "Status",
        ]
        ws2.append(signals_headers)

        for signal in signals_sheet_data:
            row = [signal.get(h, "") for h in signals_headers]
            ws2.append(row)

        # Save
        wb.save(XLSX_FILE)
        print(f"Successfully saved to {XLSX_FILE}")

        # Summary
        verified_count = sum(
            1
            for lead in updated_leads
            if lead.get("Audit Status") == "High Confidence / Signal Verified"
        )
        print(f"Total 'High Confidence / Signal Verified' leads: {verified_count}")

    except Exception as e:
        print(f"Error: {e}")
        import traceback

        traceback.print_exc()


if __name__ == "__main__":
    main()
