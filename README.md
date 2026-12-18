# Mutual Fund Analytics — Day 1



## Day 1 outputs
- `data_ingestion.py`
- `live_nav_fetch.py`
- `requirements.txt`
- `reports/data_quality_summary.md`

Dataset Overview

Bluestock CSVs Ingested: 10 datasets loaded (87,533 total rows) with 0 duplicate rows across all files.

Missing Values: 12 missing cells total, all located in yoy_growth_pct within monthly_sip_inflows.csv (likely representing the initial 12 months with no prior-year baseline).

Data Types: Several date columns are currently stored as strings (str) and will need conversion to datetime before time-series analysis or SQL ingestion.

Fund Master & AMFI Code Validation

Fund Master Coverage: 40 unique schemes across 10 fund houses, 2 categories (Equity, Debt), 12 sub-categories, 5 risk categories, and 32 Regular / 8 Direct plans.

Referential Integrity: All 40 / 40 AMFI codes in fund_master exist in nav_history (0 missing codes, 0 extra codes).

Live NAV Fetch (api.mfapi.in) Findings

Rows Fetched: 20,613 live NAV rows across 6 endpoints with 0 missing values.

Scheme-Code Mismatches (5 of 6): Only code 118632 matched its assigned label (Nippon India Large Cap Fund). The other five returned different schemes than specified in the task prompt:

125497 (HDFC_Top_100_Direct) → SBI Small Cap Fund - Direct Plan - Growth

119551 (SBI_Bluechip) → Aditya Birla Sun Life Banking & PSU Debt Fund - Direct Plan - IDCW

120503 (ICICI_Bluechip) → Axis ELSS - Tax Saver Fund - Direct Plan - Growth

119092 (Axis_Bluechip) → HDFC Money Market Fund - Direct Plan - Growth

120841 (Kotak_Bluechip) → Quant Mid Cap Fund - Direct Plan - Growth

Value Anomaly: Scheme code 120503 contains 1 non-positive NAV row (<= 0), which must be inspected and handled prior to return calculations.

Next Steps for Day 2
