import pandas as pd

# Load input Excel (first 10 rows)
df_input = pd.read_excel("docs/aitf様_企業名募集職種調査.xlsx").head(10)
input_cols = ["企業名（日本語正式名称）", "募集職種"]
df_input = df_input[input_cols].rename(
    columns={"企業名（日本語正式名称）": "company_name", "募集職種": "job_title"}
)

# Load output CSV
try:
    df_output = pd.read_csv("output/results.csv")
    # Normalize company names in output (strip potential whitespace)
    df_output["company_name"] = df_output["company_name"].astype(str).str.strip()
    df_output["job_title"] = df_output["job_title"].astype(str).str.strip()
except FileNotFoundError:
    print("Output file not found.")
    exit()

# Prepare table header
print(
    "| Company Name | Job Designation | Poster Name | Email ID | LinkedIn Profile | Confidence Level |"
)
print("| :--- | :--- | :--- | :--- | :--- | :--- |")

# Iterate through input rows and find match in output
for _, row in df_input.iterrows():
    company = row["company_name"].strip()
    job = row["job_title"].strip()

    match = df_output[
        (df_output["company_name"] == company) & (df_output["job_title"] == job)
    ]

    if not match.empty:
        # Take the first match (highest confidence usually first or only one)
        res = match.iloc[0]
        poster = res.get("contact_name", "Not Found")
        email = res.get("contact_email", "Not Found")
        linkedin = res.get("contact_linkedin", "Not Found")
        confidence = res.get("confidence_score", "0")

        # Clean up 'Nothing available.' or empty strings
        if str(poster) == "Nothing available." or str(poster) == "nan":
            poster = "Not Found"
        if str(email) == "Nothing available." or str(email) == "nan":
            email = "Not Found"
        if str(linkedin) == "Nothing available." or str(linkedin) == "nan":
            linkedin = "Not Found"

        print(f"| {company} | {job} | {poster} | {email} | {linkedin} | {confidence} |")
    else:
        print(f"| {company} | {job} | Not Found (Run Required) | - | - | - |")
