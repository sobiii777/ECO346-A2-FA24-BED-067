"""q1_indices.py - Question 1: ranking the world three ways.

Goalpost scores for six indicators, three indices (I1, I2, I3), world ranks
of all 137 countries, and Figure 1: a slopegraph of my six countries' ranks.
Run from the repository root:  python code/q1_indices.py
"""

import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
sys.path.insert(0, "code")
from common import cross_section, MINE, NAMES, COLORS, FOCUS, save, caption

X = cross_section()

# ---- 1. Goalpost scores -----------------------------------------------------
# score = (x - min) / (max - min), then cut at 0 and 1 (clip).
# GDP is scored in logs; under-5 mortality is reversed (min 200, max 0),
# so a LOWER mortality gives a HIGHER score.
GOALPOSTS = {                       # column: (min, max)
    "gdppc_ppp":  (np.log(100), np.log(75000)),
    "life_exp":   (20, 85),
    "u5mr":       (200, 0),         # reversed
    "ter_gross":  (0, 100),
    "internet":   (0, 100),
    "lfp_female": (0, 100),
}
S = pd.DataFrame(index=X.index)
for col, (lo, hi) in GOALPOSTS.items():
    x = np.log(X[col]) if col == "gdppc_ppp" else X[col]
    S[col] = ((x - lo) / (hi - lo)).clip(0, 1)

FIVE = ["gdppc_ppp", "life_exp", "u5mr", "ter_gross", "internet"]
SIX = FIVE + ["lfp_female"]

# ---- 2. Three indices --------------------------------------------------------
S["I1"] = S[FIVE].mean(axis=1)                         # arithmetic mean of 5
# geometric mean = exp(mean of logs); a score of 0 would make it 0
S["I2"] = np.exp(np.log(S[FIVE]).mean(axis=1))         # geometric mean of 5
S["I3"] = S[SIX].mean(axis=1)                          # arithmetic mean of 6

# ---- 3. World ranks: 1 = highest index ---------------------------------------
for i in ["I1", "I2", "I3"]:
    S["rank_" + i] = S[i].rank(ascending=False, method="min").astype(int)

S.round(4).to_csv("figures/q1_scores_ranks.csv")       # full table, for checking
R = S.loc[MINE, ["rank_I1", "rank_I2", "rank_I3"]]

# ---- 4. Figure 1: slopegraph --------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 6.2))
xs = [0, 1, 2]
for c in MINE:
    ranks = R.loc[c].values
    lw, alpha = (3.0, 1) if c == FOCUS else (1.8, 0.9)
    ax.plot(xs, ranks, color=COLORS[c], lw=lw, alpha=alpha, marker="o", ms=6,
            zorder=3)
    # direct labels: name + rank on the left, rank on the middle, rank + name on the right
    ax.text(-0.06, ranks[0], f"{NAMES[c]}  {ranks[0]}", ha="right", va="center",
            color=COLORS[c], fontsize=9.5, fontweight="bold" if c == FOCUS else None)
    ax.text(1, ranks[1] - 2.2, str(ranks[1]), ha="center", va="bottom",
            color=COLORS[c], fontsize=8.5)
    ax.text(2.06, ranks[2], f"{ranks[2]}  {NAMES[c]}", ha="left", va="center",
            color=COLORS[c], fontsize=9.5, fontweight="bold" if c == FOCUS else None)

ax.set_xticks(xs)
ax.set_xticklabels(["I1\narithmetic mean,\n5 indicators", "I2\ngeometric mean,\n5 indicators",
                    "I3\narithmetic mean,\n5 + women's LFP"], fontsize=9)
ax.xaxis.tick_top()
ax.set_xlim(-0.75, 2.75)
ax.set_ylim(137.5, 0.5)                     # rank 1 at the top
ax.set_yticks([1, 20, 40, 60, 80, 100, 120, 137])
ax.set_ylabel("World rank among 137 countries (1 = highest)")
for x in xs:
    ax.axvline(x, color="#DDDDDD", lw=0.8, zorder=1)
ax.spines["bottom"].set_visible(False)
ax.spines["left"].set_color("#999999")
ax.tick_params(axis="x", length=0)

pak = R.loc["PAK"]
ax.set_title("Adding women's labor force participation moves ranks more\n"
             "than switching to a geometric mean", fontsize=11.5, pad=52)
caption(fig, "Source: World Bank WDI, latest value 2019-2024. 137 countries with all eight indicators.\n"
             "Scores use fixed goalposts (GDP per capita in logs; under-5 mortality reversed), cut at 0 and 1.")
fig.subplots_adjust(left=0.08, right=0.92, top=0.78, bottom=0.08)
save(fig, "fig1_slopegraph")

# ---- 5. Numbers to report -----------------------------------------------------
print("=== Question 1 ===")
print(R.rename(index=NAMES).to_string())
print(f"\nFocus country {NAMES[FOCUS]}: I1 = {R.loc[FOCUS, 'rank_I1']}, "
      f"I2 = {R.loc[FOCUS, 'rank_I2']}, I3 = {R.loc[FOCUS, 'rank_I3']}")
d12 = (R.rank_I2 - R.rank_I1).abs()
d13 = (R.rank_I3 - R.rank_I1).abs()
print(f"Mean absolute rank change, my 6:  I1->I2 = {d12.mean():.1f}   I1->I3 = {d13.mean():.1f}")
D12 = (S.rank_I2 - S.rank_I1).abs(); D13 = (S.rank_I3 - S.rank_I1).abs()
print(f"Mean absolute rank change, all 137: I1->I2 = {D12.mean():.1f}   I1->I3 = {D13.mean():.1f}")
print("Scores of my six:")
print(S.loc[MINE, SIX + ["I1", "I2", "I3"]].round(3).rename(index=NAMES).to_string())
