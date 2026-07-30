import pandas as pd
from sqlalchemy import create_engine

# Create SQLite connection
engine = create_engine("sqlite:///bluestock_mf.db")

# Load cleaned CSVs into database
pd.read_csv("data/processed/02_nav_history_cleaned.csv").to_sql(
    "fact_nav", engine, if_exists="replace", index=False
)

pd.read_csv("data/processed/08_investor_transactions_cleaned.csv").to_sql(
    "fact_transactions", engine, if_exists="replace", index=False
)

pd.read_csv("data/processed/07_scheme_performance_cleaned.csv").to_sql(
    "fact_performance", engine, if_exists="replace", index=False
)

print("All cleaned datasets loaded into SQLite successfully!")