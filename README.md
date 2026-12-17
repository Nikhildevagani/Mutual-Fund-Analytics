# Mutual Fund Analytics — Day 1

## Setup
1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Copy the 10 internship-provided CSV files into `data/raw/`.
4. Run `python data_ingestion.py`.
5. Run `python live_nav_fetch.py`.

## Important
- Keep original internship datasets unchanged in `data/raw/`.
- The NAV script writes the six API responses as CSV files in `data/raw/`.
- Review the generated report and add dataset-specific findings before committing.
- Do not commit credentials, private data, or files prohibited by your internship instructions.

## Day 1 outputs
- `data_ingestion.py`
- `live_nav_fetch.py`
- `requirements.txt`
- `reports/data_quality_summary.md`
