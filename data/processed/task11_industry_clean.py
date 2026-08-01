import pandas as pd

df = pd.read_csv("data/raw/06_industry_folio_count.csv")

df = df.drop_duplicates()
df = df.dropna(how="all")

for col in df.columns:
    if df[col].dtype == "object":
        df[col] = df[col].fillna("Unknown").str.strip()
    else:
        df[col] = df[col].fillna(0)

df.to_csv(
    "data/processed/06_industry_folio_count_cleaned.csv",
    index=False
)

print("06_industry_folio_count cleaned successfully!")
print(df.info())