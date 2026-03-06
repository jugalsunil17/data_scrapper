import pandas as pd
import os

# Define the directory
docs_dir = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/"

# List of files in order
files = [
    "Job_Leads_1-50_DeepCleaned.xlsx",
    "Job_Leads_51-100_DeepCleaned.xlsx",
    "Job_Leads_101-130_DeepCleaned.xlsx",
    "Job_Leads_131-End_DeepCleaned.xlsx",
]

# Read and combine dataframes
combined_df = pd.DataFrame()

for file in files:
    file_path = os.path.join(docs_dir, file)
    print(f"Reading {file_path}...")
    try:
        df = pd.read_excel(file_path)
        combined_df = pd.concat([combined_df, df], ignore_index=True)
    except Exception as e:
        print(f"Error reading {file}: {e}")

# Save the combined DataFrame to CSV
output_csv = os.path.join(docs_dir, "Job_Leads_Final_DeepCleaned_Combined.csv")
combined_df.to_csv(output_csv, index=False, encoding="utf-8-sig")

print(f"\nSuccessfully combined {len(combined_df)} rows.")
print(f"Saved to: {output_csv}")

# Print first 5 and last 5 rows for verification
print("\n--- First 5 Rows ---")
print(
    combined_df[
        ["Company Name", "Poster Name", "Extracted Professional Email", "Link Status"]
    ]
    .head()
    .to_markdown(index=False)
)

print("\n--- Last 5 Rows ---")
print(
    combined_df[
        ["Company Name", "Poster Name", "Extracted Professional Email", "Link Status"]
    ]
    .tail()
    .to_markdown(index=False)
)
