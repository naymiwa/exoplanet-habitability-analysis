"""Fetch the raw exoplanet sample directly from the NASA Exoplanet Archive
TAP service, so the dataset in data/exoplanets_raw.csv is reproducible from
scratch rather than hand-typed.

Source: https://exoplanetarchive.ipac.caltech.edu/docs/TAP/usingTAP.html
Table used: pscomppars (Planetary Systems Composite Parameters) — the
archive's recommended "best available value per planet" table.
"""
from pathlib import Path

import pandas as pd
import requests

TAP_URL = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "exoplanets_raw.csv"

# A curated sample spanning well-studied temperate rocky planets (TRAPPIST-1,
# Proxima b, TOI-700 d, ...) and a few hot gas giants for contrast.
PLANET_NAMES = [
    "Kepler-452 b", "Kepler-186 f", "Proxima Cen b", "TRAPPIST-1 e",
    "TRAPPIST-1 f", "TRAPPIST-1 g", "Kepler-62 f", "Kepler-62 e",
    "Kepler-22 b", "Teegarden's Star b", "GJ 273 b", "Kepler-442 b",
    "Kepler-1649 c", "TOI-700 d", "K2-18 b", "HD 40307 g",
    "Kepler-283 c", "Kepler-296 e", "Ross 128 b", "LHS 1140 b",
    "Wolf 1061 c", "Kepler-69 c", "55 Cnc e", "WASP-12 b",
    "HD 209458 b", "Kepler-10 b",
]

COLUMNS = {
    "pl_name": "planet_name",
    "hostname": "host_star",
    "st_teff": "st_teff_k",
    "st_rad": "st_rad_solar",
    "pl_orbper": "orbital_period_days",
    "pl_rade": "pl_rade_earth",
    "pl_bmasse": "pl_bmasse_earth",
    "pl_orbsmax": "pl_orbsmax_au",
    "disc_year": "discovery_year",
}


def fetch() -> pd.DataFrame:
    name_list = ",".join("'{}'".format(name.replace("'", "''")) for name in PLANET_NAMES)
    query = (
        f"select {','.join(COLUMNS)} from pscomppars "
        f"where pl_name in ({name_list}) order by disc_year, pl_name"
    )
    response = requests.get(TAP_URL, params={"query": query, "format": "csv"}, timeout=30)
    response.raise_for_status()
    from io import StringIO

    df = pd.read_csv(StringIO(response.text)).rename(columns=COLUMNS)
    df["st_teff_k"] = df["st_teff_k"].round(0).astype(int)
    for col in ["st_rad_solar", "orbital_period_days", "pl_rade_earth", "pl_bmasse_earth", "pl_orbsmax_au"]:
        df[col] = df[col].round(4)
    return df


if __name__ == "__main__":
    data = fetch()
    data.to_csv(OUT_PATH, index=False)
    print(f"Fetched {len(data)} planets from the NASA Exoplanet Archive -> {OUT_PATH}")
