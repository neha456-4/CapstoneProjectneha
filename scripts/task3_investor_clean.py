import pandas as pd

# Load data
df = pd.read_csv("data/raw/08_investor_transactions.csv")

# Convert transaction date to datetime
if "transaction_date" in df.columns:
    df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")

# Standardize transaction type
if "transaction_type" in df.columns:
    df["transaction_type"] = (
        df["transaction_type"]
        .str.strip()
        .str.title()
        .replace({
            "Sip": "SIP",
            "Lumpsum": "Lumpsum",
            "Redemption": "Redemption"
        })
    )

# Keep only amount > 0
if "amount_inr" in df.columns:
    df = df[df["amount_inr"] > 0]

# Remove duplicates
df = df.drop_duplicates()

# Save cleaned file
df.to_csv("data/processed/08_investor_transactions_cleaned.csv", index=False)

print("Cleaning completed successfully!")
print(df.info())