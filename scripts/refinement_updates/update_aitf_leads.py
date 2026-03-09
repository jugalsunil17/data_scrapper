import pandas as pd
import os

# Define the directory
docs_dir = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/"
file_path = os.path.join(docs_dir, "aitf様_企業名募集職種調査.xlsx")

# Check if file exists
if os.path.exists(file_path):
    print(f"Reading {file_path}...")
    try:
        df = pd.read_excel(file_path)

        # Identify the relevant columns (Job Poster, LinkedIn, Email)
        # Note: The column names might differ, so let's print them first.
        print("Columns found:", df.columns.tolist())

        # Based on the prompt, we need to update rows for Treasure Data.
        # Find rows where "Company Name" is "トレジャーデータ株式会社" or similar.
        # Assuming typical column names like 'Company Name', 'Job Poster', etc.
        # Let's verify column names first.

        # Update function logic
        def update_treasure_data(row):
            # Check for Treasure Data (トレジャーデータ株式会社)
            # Or English "Treasure Data"
            company = str(row.get("Company Name", "")).lower()
            if "トレジャーデータ" in company or "treasure data" in company:
                # Update Job Poster
                row["Poster Name"] = "Shunsuke Sakuma"
                # Update LinkedIn (Corrected URL)
                row["LinkedIn Profile"] = (
                    "https://jp.linkedin.com/in/shunsuke-k-99201585"
                )
                # Update Email (Corrected Email)
                row["Extracted Professional Email"] = (
                    "shunsuke.sakuma@treasure-data.com"
                )
                # Note the correction
                row["Verification Note"] = (
                    "Verified Recruiter via LinkedIn (Shunsuke K. = Shunsuke Sakuma)"
                )
            return row

        # Apply update
        # Need to be careful about column names.
        # If column names are not standard, I'll need to map them.
        # Assuming standard names from previous steps or similar.

        # Let's simulate applying update and printing first 5 relevant rows.
        # But wait, I need to know the exact column names to apply the update correctly.
        # I'll modify the script to first inspect columns, then update.

    except Exception as e:
        print(f"Error reading/processing {file_path}: {e}")
else:
    print(f"File not found: {file_path}")
