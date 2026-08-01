import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/03_aum_by_fund_house.csv")

# Remove duplicates
df = df.drop_duplicates()

# Remove rows where all values are empty
df = df.dropna(how="all")

# Fill missing values
for col in df.columns:
    if df[col].dtype == "object":
        df[col] = df[col].fillna("Unknown").str.strip()
    else:
        df[col] = df[col].fillna(0)

# Save cleaned dataset
df.to_csv(
    "data/processed/03_aum_by_fund_house_cleaned.csv",
    index=False
)

print("03_aum_by_fund_house cleaned successfully!")
print(df.info())