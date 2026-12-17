"""Fetch mutual fund NAV history from mfapi.in and save raw CSV files."""
from pathlib import Path
import requests
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW_DIR = ROOT / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

SCHEMES = {
    "HDFC_Top_100_Direct": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841",
}

def fetch_scheme(name: str, scheme_code: str) -> None:
    url = f"https://api.mfapi.in/mf/{scheme_code}"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    payload = response.json()

    meta = payload.get("meta", {})
    nav_rows = payload.get("data", [])
    if not nav_rows:
        print(f"WARNING: No NAV records returned for {name} ({scheme_code}).")
        return

    df = pd.DataFrame(nav_rows)
    df["scheme_code_requested"] = scheme_code
    df["scheme_name_api"] = meta.get("scheme_name")
    df["fund_house"] = meta.get("fund_house")
    df["scheme_type"] = meta.get("scheme_type")
    df["scheme_category"] = meta.get("scheme_category")

    # Keep the API's date/NAV values as returned; convert NAV to numeric for checks.
    if "nav" in df.columns:
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y", errors="coerce")

    output = RAW_DIR / f"{name}_{scheme_code}_nav.csv"
    df.to_csv(output, index=False)
    print(f"Saved {len(df)} NAV rows: {output}")
    print("API scheme name:", meta.get("scheme_name"))
    print("Columns:", list(df.columns))
    print("Missing values:\n", df.isna().sum().to_string())
    if "nav" in df.columns:
        print("Non-positive NAV rows:", int((df["nav"] <= 0).sum()))

def main():
    for name, code in SCHEMES.items():
        try:
            print("\n" + "=" * 70)
            print(f"Fetching {name} | scheme code {code}")
            fetch_scheme(name, code)
        except requests.RequestException as exc:
            print(f"HTTP/network error for {name} ({code}): {exc}")
        except (ValueError, KeyError, TypeError) as exc:
            print(f"Could not parse response for {name} ({code}): {exc}")

if __name__ == "__main__":
    main()
