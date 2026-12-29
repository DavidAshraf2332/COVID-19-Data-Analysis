from pathlib import Path
from urllib.request import urlretrieve

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data" / "covid_19_clean_complete.csv"
URL = "https://raw.githubusercontent.com/imdevskp/corona-virus-report/master/covid_19_clean_complete.csv"

if __name__ == "__main__":
    DEST.parent.mkdir(parents=True, exist_ok=True)
    if DEST.exists():
        print(f"Dataset already exists: {DEST}")
    else:
        print("Downloading historical COVID-19 dataset...")
        urlretrieve(URL, DEST)
        print(f"Saved {DEST} ({DEST.stat().st_size:,} bytes)")
