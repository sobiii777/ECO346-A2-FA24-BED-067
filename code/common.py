"""common.py - shared by every script in code/.

Reads the three data files straight from the course repository (no local
copies), builds the two samples defined in the assignment, and fixes the
countries, colours and SVG settings used by all figures.

Registration FA24-BED-067. My countries: Costa Rica (focus), Lebanon,
Bangladesh, Poland, South Africa, plus Pakistan as the common benchmark.
"""

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                      # draw to files, no screen needed
import matplotlib.pyplot as plt

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"

# ---- My six countries -------------------------------------------------------
FOCUS = "CRI"
MINE = ["CRI", "LBN", "BGD", "POL", "ZAF", "PAK"]
NAMES = {"CRI": "Costa Rica", "LBN": "Lebanon", "BGD": "Bangladesh",
         "POL": "Poland", "ZAF": "South Africa", "PAK": "Pakistan"}

# One colour per country, the same in every figure (Okabe-Ito palette,
# readable by colour-blind viewers). Costa Rica, the focus, gets the
# strongest colour; Pakistan, the benchmark, is black.
COLORS = {"CRI": "#D55E00", "LBN": "#0072B2", "BGD": "#009E73",
          "POL": "#CC79A7", "ZAF": "#E69F00", "PAK": "#000000"}

# The eight indicators of the cross-section
INDICATORS = ["gdppc_ppp", "life_exp", "u5mr", "ter_gross",
              "internet", "lfp_female", "fertility", "urban"]
LABELS = {"gdppc_ppp": "GDP per capita (log)", "life_exp": "Life expectancy",
          "u5mr": "Under-5 mortality", "ter_gross": "Tertiary enrollment",
          "internet": "Internet use", "lfp_female": "Women's labor force part.",
          "fertility": "Fertility", "urban": "Urban population"}

# ---- Figure settings --------------------------------------------------------
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.spines.top": False,          # remove non-data ink
    "axes.spines.right": False,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.titlelocation": "left",
    "svg.hashsalt": "eco346-a2",       # same SVG on every run
})
os.makedirs("figures", exist_ok=True)


def save(fig, name):
    """Save a figure as SVG in figures/, without a timestamp."""
    fig.savefig(f"figures/{name}.svg", metadata={"Date": None})
    plt.close(fig)


def caption(fig, text, y=0.01):
    """Small grey source line at the bottom-left of a figure."""
    fig.text(0.01, y, text, fontsize=7.5, color="#555555", va="bottom")


# ---- Cross-section for Questions 1-2 ----------------------------------------
def cross_section():
    """Each country's latest value 2019-2024 on the eight indicators.

    The latest year can differ by indicator, so each indicator is taken
    separately: drop missing values, sort by year, keep the last row.
    Countries missing any of the eight are dropped. Gives 137 countries.
    """
    w = pd.read_csv(BASE + "wdi_multi.csv")
    w = w[(w["year"] >= 2019) & (w["year"] <= 2024)]
    cols = {}
    for c in INDICATORS:
        cols[c] = (w.dropna(subset=[c]).sort_values("year")
                    .groupby("iso3")[c].last())
    X = pd.DataFrame(cols).dropna()            # all eight values present
    names = pd.read_csv(BASE + "countries.csv").set_index("iso3")["country"]
    X["country"] = names.reindex(X.index)
    assert len(X) == 137, f"expected 137 countries, got {len(X)}"
    return X


# ---- Panel for Questions 3-4 ------------------------------------------------
def panel():
    """Maddison GDP per capita, 1950-2022, wide: one column per country.

    Keeps countries with a value in all 73 years and drops RUS, SUN, CSK,
    YUG (the former unions overlap their successor states). Gives 141.
    """
    m = pd.read_csv(BASE + "mpd2023.csv")
    m = m[(m["year"] >= 1950) & (m["year"] <= 2022)].dropna(subset=["gdppc"])
    years = m.groupby("countrycode")["year"].nunique()
    keep = years[years == 73].index.difference(["RUS", "SUN", "CSK", "YUG"])
    P = (m[m["countrycode"].isin(keep)]
         .pivot(index="year", columns="countrycode", values="gdppc"))
    assert P.shape == (73, 141), f"expected 73 x 141, got {P.shape}"
    return P
