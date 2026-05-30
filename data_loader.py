import requests
import pandas as pd
import kagglehub
from kagglehub import KaggleDatasetAdapter

LOCAL_API      = "http://localhost:8000"
KAGGLE_DATASET = "debashis74017/nifty-50-minute-data"

def load_data(
    start: str,
    end: str,
    freq: str = "15min",
    source: str = "auto",
) -> pd.DataFrame:
    # auto: try local API first, fall back to Kaggle
    if source == "auto":
        try:
            requests.get(f"{LOCAL_API}/health", timeout=2)
            source = "api"
        except Exception:
            source = "kaggle"

    if source == "api":
        print(f"Loading from local API ({freq})...")
        r = requests.get(
            f"{LOCAL_API}/ohlc",
            params={"start": start, "end": end, "freq": freq},
        )
        df = pd.DataFrame(r.json()["data"])
        df["Datetime"] = pd.to_datetime(df["Datetime"])
        return df.set_index("Datetime")

    # Kaggle fallback — works for anyone cloning the repo
    print("Local API not found — loading from Kaggle...")
    df = kagglehub.load_dataset(
        KaggleDatasetAdapter.PANDAS,
        KAGGLE_DATASET, "",
    )
    df.columns = df.columns.str.lower()
    if "date" in df.columns:
        df["Datetime"] = pd.to_datetime(df["date"])
        df = df.set_index("Datetime")
    mask = (df.index >= start) & (df.index <= end)
    return df[mask][["open","high","low","close"]]