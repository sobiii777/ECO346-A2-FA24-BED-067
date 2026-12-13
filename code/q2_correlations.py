"""q2_correlations.py - Question 2: how the indicators move together.

Figure 2a: heatmap of Spearman (rank) correlations among the eight indicators
across 137 countries, reordered by clustering, diverging palette centred on 0.
Figure 2b: my six countries' profiles on the six goalpost scores, as small
multiples (one panel per country).
Run from the repository root:  python code/q2_correlations.py
"""

import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, leaves_list
from scipy.spatial.distance import squareform
sys.path.insert(0, "code")
from common import (cross_section, INDICATORS, LABELS, MINE, NAMES, COLORS,
                    FOCUS, save, caption)

X = cross_section()

# ---- 1. Spearman correlations ---------------------------------------------------
# GDP per capita in logs. (Spearman uses ranks, and taking logs does not change
# the ranks, so the result is the same either way; we follow the instruction.)
D = X[INDICATORS].copy()
D["gdppc_ppp"] = np.log(D["gdppc_ppp"])
C = D.corr(method="spearman")

# ---- 2. Reorder so that indicators that move together sit next to each other ---
# Distance between two indicators = 1 - r: 0 when they move together perfectly,
# 2 when they move in opposite directions. Hierarchical clustering (average
# linkage) groups close indicators; optimal_ordering puts neighbours side by side.
dist = squareform((1 - C).values, checks=False)
order = [C.columns[i] for i in leaves_list(linkage(dist, "average", optimal_ordering=True))]
C = C.loc[order, order]
C.round(3).to_csv("figures/q2_spearman.csv")

# ---- 3. Figure 2a: heatmap ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(8.2, 7))
im = ax.imshow(C.values, cmap="RdBu", vmin=-1, vmax=1)   # red < 0 < blue, white = 0
n = len(order)
for i in range(n):
    for j in range(n):
        r = C.values[i, j]
        ax.text(j, i, f"{r:.2f}", ha="center", va="center", fontsize=8.5,
                color="white" if abs(r) > 0.6 else "#222222")
labels = [LABELS[c] for c in order]
ax.set_xticks(range(n)); ax.set_xticklabels(labels, rotation=40, ha="right")
ax.set_yticks(range(n)); ax.set_yticklabels(labels)
ax.tick_params(length=0)
for s in ax.spines.values():
    s.set_visible(False)
cb = fig.colorbar(im, ax=ax, shrink=0.75, ticks=[-1, -0.5, 0, 0.5, 1])
cb.set_label("Spearman rank correlation")
cb.outline.set_visible(False)
ax.set_title("Income, health, schooling, internet and cities rise together;\n"
             "women's labor force participation moves on its own", fontsize=11.5)
caption(fig, "Source: World Bank WDI, latest value 2019-2024; 137 countries. GDP per capita in logs.\n"
             "Rows and columns ordered by hierarchical clustering (distance 1 - r, average linkage).")
fig.subplots_adjust(left=0.24, right=0.97, top=0.88, bottom=0.22)
save(fig, "fig2a_heatmap")

# ---- 4. Goalpost scores (same as Question 1) ----------------------------------------
GOALPOSTS = {"gdppc_ppp": (np.log(100), np.log(75000)), "life_exp": (20, 85),
             "u5mr": (200, 0), "ter_gross": (0, 100), "internet": (0, 100),
             "lfp_female": (0, 100)}
S = pd.DataFrame(index=X.index)
for col, (lo, hi) in GOALPOSTS.items():
    x = np.log(X[col]) if col == "gdppc_ppp" else X[col]
    S[col] = ((x - lo) / (hi - lo)).clip(0, 1)
SIX = list(GOALPOSTS)
SHORT = {"gdppc_ppp": "GDP per capita", "life_exp": "Life expectancy",
         "u5mr": "Child survival\n(u5mr reversed)", "ter_gross": "Tertiary enrollment",
         "internet": "Internet use", "lfp_female": "Women's LFP"}
world_median = S.median()

# ---- 5. Figure 2b: small multiples ------------------------------------------------
fig, axes = plt.subplots(2, 3, figsize=(10, 6.4), sharex=True, sharey=True)
y = np.arange(len(SIX))[::-1]                    # first indicator at the top
for ax, c in zip(axes.flat, MINE):
    ax.barh(y, S.loc[c, SIX], color=COLORS[c], height=0.65)
    ax.scatter(world_median[SIX], y, marker="|", s=260, color="#333333",
               linewidths=1.6, zorder=3)          # world median tick
    ax.set_title(NAMES[c] + ("  (focus)" if c == FOCUS else ""), color=COLORS[c],
                 fontsize=11)
    ax.set_xlim(0, 1)
    ax.set_xticks([0, 0.5, 1])
    ax.grid(axis="x", color="#E5E5E5", lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
for ax in axes[:, 0]:
    ax.set_yticks(y); ax.set_yticklabels([SHORT[c] for c in SIX], fontsize=9)
for ax in axes[1, :]:
    ax.set_xlabel("Goalpost score (0-1)")
fig.suptitle("South Africa's life expectancy and schooling lag its income; "
             "Lebanon's and Pakistan's women's\nparticipation is far below "
             "their other scores", x=0.01, ha="left", fontsize=11.5, fontweight="bold")
caption(fig, "Source: World Bank WDI, latest value 2019-2024. Bars: goalpost scores from Question 1. "
             "Black tick: median score of all 137 countries.")
fig.subplots_adjust(left=0.15, right=0.98, top=0.86, bottom=0.12, hspace=0.35, wspace=0.2)
save(fig, "fig2b_profiles")

# ---- 6. Numbers for the written answer -------------------------------------------
A = C.abs().to_numpy(copy=True)
np.fill_diagonal(A, np.nan)
mean_abs = pd.Series(np.nanmean(A, axis=1), index=order).sort_values()
print("=== Question 2 ===")
print("Order:", order)
print("Mean |r| with the other seven indicators:")
print(mean_abs.round(3).to_string())
print(f"\nLeast correlated indicator: {mean_abs.index[0]}")
# Departures: percentile rank (0-100) of each of my countries on each indicator.
# Life expectancy and income move together (r high), so a large gap is a departure.
pct = X[INDICATORS].rank(pct=True).mul(100).round(0)
pct["u5mr"] = 100 - pct["u5mr"]            # higher = better, like the scores
print("\nPercentile ranks among 137 (u5mr reversed):")
print(pct.loc[MINE].rename(index=NAMES).to_string())
print("\nScores of my six:")
print(S.loc[MINE].round(3).rename(index=NAMES).to_string())
print("\nWorld median scores:", world_median.round(3).to_dict())
