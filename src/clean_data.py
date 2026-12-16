"""Clean the raw exoplanet dataset and engineer habitable-zone features."""
from pathlib import Path

import numpy as np
import pandas as pd

from load_data import load_raw_data

OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "exoplanets_clean.csv"


def validate(df: pd.DataFrame) -> pd.DataFrame:
    """Drop duplicate planets and rows missing a field the analysis depends on."""
    required = ["st_teff_k", "st_rad_solar", "pl_orbsmax_au", "pl_rade_earth", "pl_bmasse_earth"]
    df = df.drop_duplicates(subset="planet_name")
    df = df.dropna(subset=required)
    return df


def add_habitable_zone_flag(df: pd.DataFrame) -> pd.DataFrame:
    """Flag planets whose orbit falls within an approximate habitable zone,
    using a simplified stellar-luminosity scaling of the solar HZ bounds."""
    df["st_luminosity_solar"] = (df["st_rad_solar"] ** 2) * (df["st_teff_k"] / 5778) ** 4
    df["hz_inner_au"] = 0.95 * np.sqrt(df["st_luminosity_solar"])
    df["hz_outer_au"] = 1.67 * np.sqrt(df["st_luminosity_solar"])
    df["in_habitable_zone"] = df["pl_orbsmax_au"].between(df["hz_inner_au"], df["hz_outer_au"])
    return df


def clean() -> pd.DataFrame:
    df = load_raw_data()
    df = validate(df)
    df = add_habitable_zone_flag(df)
    return df


if __name__ == "__main__":
    cleaned = clean()
    cleaned.to_csv(OUT_PATH, index=False)
    print(f"Wrote cleaned dataset to {OUT_PATH}")
    print(f"\nHabitable zone candidates: {cleaned['in_habitable_zone'].sum()} / {len(cleaned)}")
    print(cleaned.loc[cleaned["in_habitable_zone"], ["planet_name", "host_star"]])
