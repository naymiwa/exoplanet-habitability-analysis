# Data Sources

`exoplanets_raw.csv` is fetched directly from the
[NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/) TAP
service, using the `pscomppars` (Planetary Systems Composite Parameters)
table — the archive's recommended "best available value per planet" table.

Run `src/fetch_data.py` to regenerate this file from scratch; it issues the
exact query used and overwrites `exoplanets_raw.csv` with a fresh copy.

The sample is a curated list of 26 well-studied confirmed exoplanets
(temperate rocky planets like the TRAPPIST-1 system, Proxima Centauri b and
TOI-700 d, alongside a few hot gas giants for contrast), chosen by name
rather than a random or exhaustive query, to keep the dataset small enough
to inspect by eye.
