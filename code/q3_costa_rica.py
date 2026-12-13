"""q3_costa_rica.py - Question 3: one country, four views.

Costa Rica's GDP per capita (Maddison, 2011 dollars), 1950-2022, four panels:
(a) level, linear axis; (b) level, log axis; (c) index, 1950 = 100;
(d) log GDP per capita with a centred 5-year moving average and an HP trend.
Run from the repository root:  python code/q3_costa_rica.py
"""

import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, FixedLocator, NullLocator
from statsmodels.tsa.filters.hp_filter import hpfilter
sys.path.insert(0, "code")
from common import panel, FOCUS, NAMES, COLORS, save, caption

P = panel()
y = P[FOCUS]                                  # Costa Rica, 1950-2022
col = COLORS[FOCUS]
BASE_YEAR = 1950                              # first year of the series

# ---- 1. The four series ----------------------------------------------------------
index = 100 * y / y[BASE_YEAR]               # (c) = 100 in the base year
ly = np.log(y)                                # (d) natural log
ma5 = ly.rolling(5, center=True).mean()       # centred: t-2 ... t+2 (needs 2 years ahead)
cycle, hp = hpfilter(ly, lamb=100)            # HP trend, lambda = 100 for annual data

growth = 100 * (np.log(y[2022]) - np.log(y[1950])) / 72   # average annual growth, %

dollars = FuncFormatter(lambda v, _: f"${v:,.0f}")

# ---- 2. Figure 3: four panels ------------------------------------------------------
fig, axes = plt.subplots(2, 2, figsize=(11, 7.6))
(a, b), (c, d) = axes

a.plot(y.index, y, color=col, lw=2)
a.set_ylim(0, None)
a.yaxis.set_major_formatter(dollars)
a.set_title("(a) Level, linear axis")
a.set_ylabel("GDP per capita (2011 $)")

b.plot(y.index, y, color=col, lw=2)
b.set_yscale("log")
b.yaxis.set_major_locator(FixedLocator([2000, 4000, 8000, 16000]))
b.yaxis.set_major_formatter(dollars)
b.yaxis.set_minor_locator(NullLocator())
b.set_ylim(2500, 20000)
b.set_title("(b) Level, log axis (each gridline = doubling)")
b.annotate("1980-82\ndebt crisis", xy=(1982, y[1982]), xytext=(1986, 4400),
           fontsize=8.5, color="#444444", arrowprops=dict(arrowstyle="-", color="#888888"))
b.annotate("2020\nCOVID-19", xy=(2020, y[2020]), xytext=(2004, 17500),
           fontsize=8.5, color="#444444", arrowprops=dict(arrowstyle="-", color="#888888"))

c.plot(index.index, index, color=col, lw=2)
c.axhline(100, color="#888888", lw=0.8, ls="--")
c.set_title(f"(c) Index, {BASE_YEAR} = 100")
c.set_ylabel(f"Index ({BASE_YEAR} = 100)")
c.annotate(f"2022: {index[2022]:.0f}\n(about {index[2022] / 100:.1f} times 1950)",
           xy=(2022, index[2022]), xytext=(1990, index[2022] * 0.95), fontsize=8.5,
           color="#444444", arrowprops=dict(arrowstyle="-", color="#888888"))

d.plot(ly.index, ly, color="#BBBBBB", lw=1.4, label="ln GDP per capita")
d.plot(ma5.index, ma5, color=col, lw=2, label="Centred 5-year moving average")
d.plot(hp.index, hp, color="#1F2A44", lw=1.6, ls="--", label="HP trend (lambda = 100)")
d.set_title("(d) Log GDP per capita, with trend lines")
d.set_ylabel("ln GDP per capita")
d.legend(frameon=False, fontsize=8.5, loc="upper left")
# zoom on 2012-2022, where the two trends differ (question 3 iii)
z = d.inset_axes([0.56, 0.06, 0.41, 0.36])
zr = slice(2012, 2022)
z.plot(ly.loc[zr].index, ly.loc[zr], color="#BBBBBB", lw=1.4, marker="o", ms=2.5)
z.plot(ma5.loc[zr].index, ma5.loc[zr], color=col, lw=2)
z.plot(hp.loc[zr].index, hp.loc[zr], color="#1F2A44", lw=1.6, ls="--")
z.axvspan(2017.5, 2022.5, color="#F2F2F2", zorder=0)
z.set_xlim(2011.5, 2022.5)
z.set_xticks([2014, 2018, 2022])
z.tick_params(labelsize=7.5)
z.set_title("2012-2022 (shaded: 2018-22)", fontsize=8, loc="left", fontweight="normal")
for s in z.spines.values():
    s.set_visible(True); s.set_color("#999999")

for ax in axes.flat:
    ax.set_xlim(1948, 2024)
    ax.grid(axis="y", color="#E5E5E5", lw=0.8)
    ax.set_axisbelow(True)

fig.suptitle(f"Costa Rica's income per person grew about fivefold since 1950, "
             f"{growth:.2f}% a year on average,\nwith deep falls in the early 1980s "
             f"and in 2020", x=0.01, ha="left", fontsize=12.5, fontweight="bold")
caption(fig, "Source: Maddison Project Database 2023, GDP per capita in 2011 dollars. "
             "Moving average undefined in 1950-51 and 2021-22 (centred window).")
fig.subplots_adjust(left=0.08, right=0.98, top=0.87, bottom=0.08, hspace=0.35, wspace=0.25)
save(fig, "fig3_costa_rica")

# ---- 3. Numbers to report -------------------------------------------------------
print("=== Question 3 ===")
print(f"Base year: {BASE_YEAR}")
print(f"Average annual growth 1950-2022: {growth:.2f}%")
print(f"Index in 2022: {index[2022]:.1f}")
print("\nLast years, log GDP per capita and trends:")
print(pd.DataFrame({"ln_y": ly, "MA5": ma5, "HP": hp}).loc[2015:2022].round(4).to_string())
