import pandas as pd

# Load data
file_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Audited_Cleaned.csv"
df = pd.read_csv(file_path)

# Columns to group by
group_cols = [
    "Company Name",
    "Poster Name",
    "LinkedIn Profile",
    "Extracted Professional Email",
    "Source Platform",
    "Verification Note",
    "Audit Status",
]


# Function to consolidate job designations
def consolidate_jobs(series):
    # Unique jobs, remove nan, join with ", "
    jobs = sorted(
        list(set([str(j) for j in series if pd.notna(j) and str(j) != "nan"]))
    )
    return ", ".join(jobs)


# Function to get highest confidence (assuming logic, or just first non-null)
def get_confidence(series):
    # If confidence levels are High, Medium, Low, we could rank them.
    # For now, let's take the first one or the most frequent.
    # Let's verify columns first.
    return series.iloc[0] if not series.empty else ""


# Aggregation logic
# Check if 'Confidence Level' exists
agg_dict = {"Job Designation": consolidate_jobs}
if "Confidence Level" in df.columns:
    agg_dict["Confidence Level"] = "first"  # Simplified for now

# Perform grouping
consolidated_df = df.groupby(group_cols, as_index=False).agg(agg_dict)

# Reorder columns to put Job Designation near Company
cols = list(consolidated_df.columns)
# Move Job Designation to index 2
cols.insert(2, cols.pop(cols.index("Job Designation")))
consolidated_df = consolidated_df[cols]

# Save
output_path = "/Users/jugal.sunil/projects/deepsearch/Recruiter-Finder/docs/Job_Leads_Consolidated_Master.xlsx"
consolidated_df.to_excel(output_path, index=False)

# Show Example
print("### Example of Merged Entry")
# Find a company with multiple jobs merged (e.g., ExaWizards or Treasure Data)
# Check for a row with comma in Job Designation
merged_example = consolidated_df[
    consolidated_df["Job Designation"].str.contains(",", na=False)
].head(1)
if not merged_example.empty:
    print(merged_example.to_markdown(index=False))
else:
    print("No merged entries found (or only single jobs exist).")
    print(consolidated_df.head(1).to_markdown(index=False))
