"""Load and summarize the raw exoplanet dataset."""
from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "exoplanets_raw.csv"


def load_raw_data() -> pd.DataFrame:
    return pd.read_csv(DATA_PATH)


def summarize(df: pd.DataFrame) -> None:
    print(f"Rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    print("\nMissing values per column:")
    print(df.isna().sum())
    print("\nNumeric summary:")
    print(df.describe())


if __name__ == "__main__":
    data = load_raw_data()
    summarize(data)
