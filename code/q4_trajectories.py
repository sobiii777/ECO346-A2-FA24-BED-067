"""q4_trajectories.py - Question 4: my countries among the world's trajectories.

Figure 4a: all 141 countries as thin grey lines (log axis), my six in colour.
Figure 4b: event time - GDP per capita around each country's doubling year.
Figure 4c: sigma convergence - SD of log GDP per capita, my six vs all 141.
Run from the repository root:  python code/q4_trajectories.py
"""

import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, FixedLocator, NullLocator
sys.path.insert(0, "code")
from common import panel, MINE, NAMES, COLORS, FOCUS, save, caption

P = panel()                                   # 73 years x 141 countries
SOURCE = "Source: Maddison Project Database 2023, GDP per capita in 2011 dollars; 141 countries with data in every year 1950-2022."
dollars = FuncFormatter(lambda v, _: f"${v:,.0f}")

# ---- Figure 4a: all trajectories -------------------------------------------------
fig, ax = plt.subplots(figsize=(9.5, 6.4))
for c in P.columns.difference(MINE):
    ax.plot(P.index, P[c], color="#C8C8C8", lw=0.6, alpha=0.7, zorder=1)
for c in MINE:
    ax.plot(P.index, P[c], color=COLORS[c], lw=3 if c == FOCUS else 2, zorder=3)

# labels at the right-hand end, nudged apart so they don't overlap
end = P.loc[2022, MINE].sort_values()
pos = np.log10(end.values).copy()
MIN_GAP = 0.09                                   # in log10 units
for i in range(1, len(pos)):
    pos[i] = max(pos[i], pos[i - 1] + MIN_GAP)
for (c, v), p in zip(end.items(), pos):
    ax.text(2023.5, 10 ** p, f"{NAMES[c]}  ${v:,.0f}", color=COLORS[c], va="center",
            fontsize=9.5, fontweight="bold" if c == FOCUS else None)

ax.set_yscale("log")
ax.set_ylim(300, 200000)
ax.yaxis.set_major_locator(FixedLocator([500, 1000, 2000, 5000, 10000, 20000, 50000, 100000]))
ax.yaxis.set_major_formatter(dollars)
ax.yaxis.set_minor_locator(NullLocator())
ax.set_xlim(1950, 2022)
ax.set_ylabel("GDP per capita (2011 $, log scale)")
ax.grid(axis="y", color="#EEEEEE", lw=0.8)
ax.set_title("Poland pulled away after 1990 and Bangladesh rose from the bottom,\n"
             "while Lebanon collapsed in its civil war and South Africa stalled", fontsize=11.5)
caption(fig, SOURCE + "\nGrey: the other 135 countries.")
fig.subplots_adjust(left=0.11, right=0.78, top=0.88, bottom=0.12)
save(fig, "fig4a_trajectories")

# ---- Figure 4b: event time -----------------------------------------------------
# Doubling year = first year after 1950 in which GDP per capita is at least
# twice its 1950 value. t = 0 there; index = 100 at t = 0; window -10 ... +25.
doubling = {}
ends = []                                        # where each line ends, for labels
fig, ax = plt.subplots(figsize=(9.5, 6.2))
for c in MINE:
    y = P[c]
    years = y.index[(y >= 2 * y[1950]) & (y.index > 1950)]
    t0 = int(years.min())
    doubling[c] = t0
    win = y.loc[max(1950, t0 - 10): min(2022, t0 + 25)]
    t = win.index - t0
    idx = 100 * win / y[t0]
    ax.plot(t, idx, color=COLORS[c], lw=3 if c == FOCUS else 2)
    ends.append((idx.iloc[-1], t[-1], c, t0))
# labels at each line's end, nudged at least 9 index points apart;
# a short grey leader joins a label that had to move to its line
ends.sort()
ypos = [e[0] for e in ends]
for i in range(1, len(ypos)):
    ypos[i] = max(ypos[i], ypos[i - 1] + 9)
for (v, tl, c, t0), yp in zip(ends, ypos):
    if abs(yp - v) > 3:
        ax.plot([tl + 0.1, tl + 0.5], [v, yp], color="#999999", lw=0.7)
    ax.text(tl + 0.6, yp, f"{NAMES[c]} ({t0})", color=COLORS[c], va="center",
            fontsize=9, fontweight="bold" if c == FOCUS else None)
ax.axvline(0, color="#888888", lw=0.8, ls="--")
ax.axhline(100, color="#888888", lw=0.8, ls="--")
ax.set_xlim(-10.5, 31)
ax.set_xticks(range(-10, 26, 5))
ax.set_xlabel("Years since GDP per capita first doubled its 1950 level (t = 0)")
ax.set_ylabel("Index (= 100 in the doubling year)")
ax.grid(axis="y", color="#EEEEEE", lw=0.8)
ax.set_title("After doubling, Bangladesh and Poland kept climbing,\n"
             "while Lebanon collapsed in its civil war", fontsize=11.5)
caption(fig, SOURCE + "\nDoubling year in brackets. Lines end at t = +25 or at 2022, whichever comes first.")
fig.subplots_adjust(left=0.09, right=0.97, top=0.88, bottom=0.17)
save(fig, "fig4b_event_time")

# ---- Figure 4c: sigma convergence ----------------------------------------------
# Standard deviation of ln GDP per capita across countries, each year.
# Sample standard deviation (n - 1), as R's sd(), Stata and pandas use.
L = np.log(P)
sd6 = L[MINE].std(axis=1, ddof=1)
sd_all = L.std(axis=1, ddof=1)
fig, ax = plt.subplots(figsize=(9.5, 5.6))
ax.plot(sd_all.index, sd_all, color="#555555", lw=2)
ax.plot(sd6.index, sd6, color=COLORS[FOCUS], lw=2.5)
ax.text(2022.6, sd_all[2022], f"All 141 countries\n{sd_all[1950]:.2f} -> {sd_all[2022]:.2f}",
        color="#555555", va="center", fontsize=9.5)
ax.text(2022.6, sd6[2022], f"My six countries\n{sd6[1950]:.2f} -> {sd6[2022]:.2f}",
        color=COLORS[FOCUS], va="center", fontsize=9.5, fontweight="bold")
ax.annotate(f"Peak {sd6.max():.2f} in {sd6.idxmax()}", xy=(sd6.idxmax(), sd6.max()),
            xytext=(1984, 0.965), fontsize=8.5, color="#444444",
            arrowprops=dict(arrowstyle="-", color="#888888"))
ax.set_xlim(1950, 2022)
ax.set_ylim(0.5, 1.4)
ax.set_ylabel("Standard deviation of ln GDP per capita")
ax.grid(axis="y", color="#EEEEEE", lw=0.8)
ax.set_title("The world diverged since 1950; my six countries spread apart until 1973,\n"
             "then drew slightly closer", fontsize=11.5)
caption(fig, SOURCE + "\nSample standard deviation (n - 1) across countries in each year.")
fig.subplots_adjust(left=0.09, right=0.8, top=0.86, bottom=0.15)
save(fig, "fig4c_sigma")

# ---- Numbers to report -----------------------------------------------------------
print("=== Question 4 ===")
for c in MINE:
    print(f"Doubling year {NAMES[c]:13s} {doubling[c]}   (1950 = ${P.loc[1950, c]:,.0f})")
print(f"\nFocus country doubling year: {doubling[FOCUS]}")
print(f"SD of ln GDP per capita, my six:  1950 = {sd6[1950]:.2f}   2022 = {sd6[2022]:.2f}")
print(f"SD of ln GDP per capita, all 141: 1950 = {sd_all[1950]:.2f}   2022 = {sd_all[2022]:.2f}")
print(f"(population SD, n: my six 1950 = {L[MINE].std(axis=1, ddof=0)[1950]:.2f}, "
      f"2022 = {L[MINE].std(axis=1, ddof=0)[2022]:.2f})")
print(f"My six: peak {sd6.max():.2f} in {sd6.idxmax()}, lowest {sd6.min():.2f} in {sd6.idxmin()}")
