
from pathlib import Path
import pandas as pd

raw = Path("data/raw")

fund_file = next(raw.glob("*01_fund_master.csv"))
performance_file = next(raw.glob("*07_scheme_performance.csv"))
nav_file = next(raw.glob("*02_nav_history.csv"))

fund = pd.read_csv(fund_file)
performance = pd.read_csv(performance_file)
nav = pd.read_csv(nav_file)

print("\n========== FUND MASTER EXPLORATION ==========")

for column in ["fund_house", "category", "sub_category", "risk_category"]:
    print(f"\nUnique values in {column}:")
    print(fund[column].dropna().unique())

print("\nTotal schemes:", len(fund))
print("Unique AMFI codes:", fund["amfi_code"].nunique())

print("\nPlan distribution:")
print(fund["plan"].value_counts())

print("\nRisk grades in scheme performance:")
print(performance["risk_grade"].value_counts())

print("\n========== AMFI CODE VALIDATION ==========")

fund_codes = set(fund["amfi_code"].dropna())
nav_codes = set(nav["amfi_code"].dropna())

missing_codes = fund_codes - nav_codes
extra_codes = nav_codes - fund_codes

print("Unique fund master codes:", len(fund_codes))
print("Unique NAV history codes:", len(nav_codes))
print("Codes matched:", len(fund_codes & nav_codes))
print("Codes missing in NAV:", len(missing_codes))
print("Missing codes:", sorted(missing_codes))
print("Extra NAV codes:", len(extra_codes))

if not missing_codes:
    print("\nSUCCESS: Every fund master AMFI code exists in NAV history.")
else:
    print("\nWARNING: Some AMFI codes are missing from NAV history.")
