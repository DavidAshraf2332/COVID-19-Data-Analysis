from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = [ROOT / "data" / "covid_19_clean_complete.csv", ROOT / "covid_19_clean_complete.csv"]
DATA = next((p for p in CANDIDATES if p.exists()), None)
REQUIRED = {"Country/Region", "Date", "Confirmed", "Deaths", "Recovered", "Active", "WHO Region"}

if __name__ == "__main__":
    if DATA is None:
        raise FileNotFoundError("Dataset missing. Run python scripts/download_data.py")
    df = pd.read_csv(DATA)
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    df["Date"] = pd.to_datetime(df["Date"], errors="raise")
    if df.duplicated().any():
        raise ValueError(f"Duplicate rows: {df.duplicated().sum()}")
    print(f"Validated {len(df):,} rows × {len(df.columns)} columns")
    print(f"Date range: {df.Date.min().date()} to {df.Date.max().date()}")
    print(f"Negative Active values retained for review: {(df.Active < 0).sum()}")
