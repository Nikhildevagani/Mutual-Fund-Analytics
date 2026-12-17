"""Load and inspect CSV datasets in data/raw; write an initial quality report."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW_DIR = ROOT / "data" / "raw"
REPORT_DIR = ROOT / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

def main():
    csv_files = sorted(RAW_DIR.glob("*.csv"))
    if not csv_files:
        print(f"No CSV files found in {RAW_DIR}")
        print("Copy the 10 internship-provided CSV files into data/raw and rerun.")
        return

    print(f"Found {len(csv_files)} CSV file(s).")
    report = [
        "# Initial Data Quality Summary",
        "",
        f"CSV files discovered: **{len(csv_files)}**",
        "",
        "| File | Rows | Columns | Duplicate rows | Missing cells |",
        "|---|---:|---:|---:|---:|",
    ]

    for file in csv_files:
        try:
            df = pd.read_csv(file)
        except Exception as exc:
            print(f"\nERROR reading {file.name}: {exc}")
            report.append(f"| {file.name} | READ ERROR | - | - | - |")
            continue

        print("\n" + "=" * 80)
        print(f"FILE: {file.name}")
        print("\nSHAPE:", df.shape)
        print("\nDATA TYPES:\n", df.dtypes.to_string())
        print("\nFIRST 5 ROWS:\n", df.head().to_string())
        print("\nMISSING VALUES:\n", df.isna().sum().to_string())
        print("\nDUPLICATE ROWS:", int(df.duplicated().sum()))

        report.append(
            f"| {file.name} | {len(df)} | {len(df.columns)} | "
            f"{int(df.duplicated().sum())} | {int(df.isna().sum().sum())} |"
        )

    report += [
        "",
        "## Review notes",
        "",
        "- Review read errors, missing values, duplicate rows, unexpected data types, and unusual values.",
        "- Do not delete or overwrite raw source files.",
        "- Add dataset-specific findings after reviewing the printed column names and sample rows.",
        "- AMFI scheme-code validation is handled separately in the live NAV / validation workflow.",
        "",
    ]
    out = REPORT_DIR / "data_quality_summary.md"
    out.write_text("\n".join(report), encoding="utf-8")
    print(f"\nInitial report written to: {out}")

if __name__ == "__main__":
    main()
