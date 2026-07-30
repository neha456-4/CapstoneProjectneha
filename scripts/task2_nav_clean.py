import pandas as pd

df = pd.read_csv("data/raw/02_nav_history.csv")

print(df.head())
print(df.info())
# Convert date to datetime
df["date"] = pd.to_datetime(df["date"])

# Sort by amfi_code and date
df = df.sort_values(by=["amfi_code", "date"])

# Forward fill missing NAV
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# Remove duplicate rows
df = df.drop_duplicates()

# Keep only valid NAV values
df = df[df["nav"] > 0]

# Save cleaned file
df.to_csv("data/processed/02_nav_history_cleaned.csv", index=False)

print("Cleaning completed successfully!")
print(df.info())