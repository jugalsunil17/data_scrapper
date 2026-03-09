import pandas as pd

# Load original input
df = pd.read_excel("docs/aitf様_企業名募集職種調査.xlsx")

# Slice rows 11-30 (indices 10 to 29 inclusive, so 10:30)
df_slice = df.iloc[10:30]

# Save to temp file
df_slice.to_excel("docs/temp_input_11_30.xlsx", index=False)
print(f"Created docs/temp_input_11_30.xlsx with {len(df_slice)} rows.")
