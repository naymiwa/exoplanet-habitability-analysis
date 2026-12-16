# Exoplanet Habitability Analysis

A small end-to-end data-analysis project exploring confirmed exoplanets and
estimating which ones orbit within their host star's habitable zone (the
distance range where liquid water could exist on a rocky surface).

## Dataset

`data/exoplanets_raw.csv` is fetched directly from the **NASA Exoplanet
Archive** (via its public TAP API) by `src/fetch_data.py` — a curated
sample of 26 well-studied confirmed exoplanets (e.g. TRAPPIST-1 system,
Proxima Centauri b, Kepler-452 b, 55 Cancri e, hot Jupiters like
WASP-12 b) with stellar and planetary parameters: stellar temperature and
radius, orbital period and semi-major axis, planet radius and mass, and
discovery year. See `data/SOURCES.md` for the exact query and how to
reproduce the fetch.

## Method

1. **`src/fetch_data.py`** — queries the NASA Exoplanet Archive and writes
   `data/exoplanets_raw.csv`.
2. **`src/load_data.py`** — loads the raw CSV and prints a quick summary
   (missing values, descriptive statistics).
3. **`src/clean_data.py`** — drops duplicate planets and any row missing a
   field the analysis depends on, derives stellar luminosity from
   temperature and radius, computes approximate habitable-zone boundaries
   (scaled from the Sun's HZ by `sqrt(luminosity)`), and flags each planet
   as inside or outside that zone. Writes `data/exoplanets_clean.csv`.
4. **`src/analyze.py`** — plots every planet's orbit against its star's
   luminosity with the habitable-zone boundaries overlaid, and a
   mass-radius plot colored by habitable-zone status. Figures are saved
   to `figures/`.

## Findings

- 11 of the 26 sampled planets fall within the estimated habitable zone,
  including Proxima Centauri b, TRAPPIST-1 e/f, TOI-700 d, K2-18 b and
  LHS 1140 b — all planets orbiting cool M-dwarf stars, where the
  habitable zone sits much closer in than it does around the Sun.
- The hot Jupiters in the sample (WASP-12 b, HD 209458 b) and the
  ultra-short-period rocky planets (55 Cancri e, Kepler-10 b) are, as
  expected, far too close to their stars to be habitable.
- The mass-radius relation shows a clear split between the rocky,
  roughly Earth-sized habitable-zone candidates and the larger,
  lower-density gas giants.

See `figures/habitable_zone_scatter.png` and `figures/mass_radius.png`.

## Limitations

The habitable-zone boundaries used here are a simplified luminosity
scaling, not the full Kopparapu et al. climate-model estimates. This
project is meant as a compact demonstration of a data-fetching, cleaning
and analysis workflow, not a research-grade habitability catalog.

## Running it

```bash
pip install -r requirements.txt
python src/fetch_data.py
python src/load_data.py
python src/clean_data.py
python src/analyze.py
```

## Project structure

```
data/       raw and cleaned datasets, source notes
src/        loading, cleaning, and analysis scripts
figures/    generated plots
```
