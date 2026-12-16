"""Clean the raw exoplanet dataset and engineer habitable-zone features."""
from pathlib import Path

import numpy as np
import pandas as pd

from load_data import load_raw_data

OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "exoplanets_clean.csv"


def impute_mass(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing planet mass using a simple mass-radius power law
    fit on the rows that do have a measured mass."""
    known = df.dropna(subset=["pl_bmasse_earth"])
    # log(mass) ~ a * log(radius) + b
    coeffs = np.polyfit(np.log(known["pl_rade_earth"]), np.log(known["pl_bmasse_earth"]), 1)
    a, b = coeffs
    estimated = np.exp(a * np.log(df["pl_rade_earth"]) + b)
    df["pl_bmasse_earth"] = df["pl_bmasse_earth"].fillna(estimated)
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
    df = impute_mass(df)
    df = add_habitable_zone_flag(df)
    return df


if __name__ == "__main__":
    cleaned = clean()
    cleaned.to_csv(OUT_PATH, index=False)
    print(f"Wrote cleaned dataset to {OUT_PATH}")
    print(f"\nHabitable zone candidates: {cleaned['in_habitable_zone'].sum()} / {len(cleaned)}")
    print(cleaned.loc[cleaned["in_habitable_zone"], ["planet_name", "host_star"]])
