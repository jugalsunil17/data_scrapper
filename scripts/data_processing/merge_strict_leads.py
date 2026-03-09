import pandas as pd
import os

# Define the directory
docs_dir = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/"

# List of files in order
files = [
    "Job_Leads_Strict_Verified.xlsx",  # Rows 1-50
    "Job_Leads_Strict_Verified_51-100.xlsx",  # Rows 51-100
    "Job_Leads_Strict_Verified_101-End.xlsx",  # Rows 101-End
]

# Read and combine dataframes
combined_df = pd.DataFrame()

for file in files:
    file_path = os.path.join(docs_dir, file)
    if os.path.exists(file_path):
        print(f"Reading {file_path}...")
        try:
            df = pd.read_excel(file_path)
            combined_df = pd.concat([combined_df, df], ignore_index=True)
        except Exception as e:
            print(f"Error reading {file}: {e}")
    else:
        print(f"Warning: File not found: {file_path}")

# Save the combined DataFrame to CSV
output_csv = os.path.join(docs_dir, "Job_Leads_Strict_Verified_Combined.csv")
combined_df.to_csv(output_csv, index=False, encoding="utf-8-sig")

print(f"\nSuccessfully combined {len(combined_df)} rows.")
print(f"Saved to: {output_csv}")

# Print first 5 and last 5 rows for verification
print("\n--- First 5 Rows ---")
print(
    combined_df[["Company Name", "Poster Name", "Source Platform", "Verification Note"]]
    .head()
    .to_markdown(index=False)
)

print("\n--- Last 5 Rows ---")
print(
    combined_df[["Company Name", "Poster Name", "Source Platform", "Verification Note"]]
    .tail()
    .to_markdown(index=False)
)
