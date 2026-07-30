import pandas as pd

# Load data
df = pd.read_csv("data/raw/07_scheme_performance.csv")

# Convert return columns to numeric
for col in ["return_1y", "return_3y", "return_5y"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Check expense ratio
if "expense_ratio" in df.columns:
    df = df[(df["expense_ratio"] >= 0.1) & (df["expense_ratio"] <= 2.5)]

# Remove duplicates
df = df.drop_duplicates()

# Save cleaned file
df.to_csv("data/processed/07_scheme_performance_cleaned.csv", index=False)

print("Cleaning completed successfully!")
print(df.info())