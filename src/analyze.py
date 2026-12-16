"""Visualize habitable-zone candidates against the full exoplanet sample."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "exoplanets_clean.csv"
FIG_DIR = Path(__file__).resolve().parent.parent / "figures"


def plot_orbit_vs_luminosity(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(8, 6))
    colors = df["in_habitable_zone"].map({True: "tab:green", False: "tab:gray"})
    ax.scatter(df["st_luminosity_solar"], df["pl_orbsmax_au"], c=colors, s=60, edgecolor="k")

    lum_range = df["st_luminosity_solar"].sort_values()
    ax.plot(lum_range, 0.95 * lum_range ** 0.5, "g--", label="HZ inner edge")
    ax.plot(lum_range, 1.67 * lum_range ** 0.5, "r--", label="HZ outer edge")

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Stellar luminosity (solar units)")
    ax.set_ylabel("Orbital semi-major axis (AU)")
    ax.set_title("Exoplanet orbits relative to the habitable zone")
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG_DIR / "habitable_zone_scatter.png", dpi=150)
    plt.close(fig)


def plot_radius_vs_mass(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(8, 6))
    colors = df["in_habitable_zone"].map({True: "tab:green", False: "tab:gray"})
    ax.scatter(df["pl_rade_earth"], df["pl_bmasse_earth"], c=colors, s=60, edgecolor="k")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Planet radius (Earth radii)")
    ax.set_ylabel("Planet mass (Earth masses)")
    ax.set_title("Mass-radius relation (green = habitable-zone candidate)")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "mass_radius.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    FIG_DIR.mkdir(exist_ok=True)
    data = pd.read_csv(DATA_PATH)
    plot_orbit_vs_luminosity(data)
    plot_radius_vs_mass(data)
    print(f"Saved figures to {FIG_DIR}")
