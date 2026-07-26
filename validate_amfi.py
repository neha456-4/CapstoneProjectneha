import pandas as pd

# Load datasets
fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

# Get unique AMFI codes
fund_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

# Check missing codes
missing = fund_codes - nav_codes

if len(missing) == 0:
    print("✅ All AMFI codes in fund_master exist in nav_history.")
else:
    print("❌ Missing AMFI Codes:")
    print(missing)

print("\nTotal fund_master codes:", len(fund_codes))
print("Total nav_history codes:", len(nav_codes))