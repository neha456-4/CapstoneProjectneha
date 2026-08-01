import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/09_portfolio_holdings.csv")

# Remove duplicates
df = df.drop_duplicates()

# Remove completely empty rows
df = df.dropna(how="all")

# Fill missing values
for col in df.columns:
    if df[col].dtype == "object":
        df[col] = df[col].fillna("Unknown").str.strip()
    else:
        df[col] = df[col].fillna(0)

# Save cleaned file
df.to_csv(
    "data/processed/09_portfolio_holdings_cleaned.csv",
    index=False
)

print("09_portfolio_holdings cleaned successfully!")
print(df.info())