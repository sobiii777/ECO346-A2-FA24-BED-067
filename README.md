# ECO346 Assignment 2: Costa Rica and five comparison countries

**Soban Farooq · FA24-BED-067 · Section A**
ECO346 Data Visualization Techniques for Economists, Fall 2026 (Dr. Rafi Amir-ud-Din)

## My countries

| | Country | Code |
|---|---|---|
| Focus | **Costa Rica** | CRI |
| 2 | Lebanon | LBN |
| 3 | Bangladesh | BGD |
| 4 | Poland | POL |
| 5 | South Africa | ZAF |
| Benchmark | Pakistan | PAK |

## How to reproduce

Language: **Python** (pandas, numpy, matplotlib, scipy, statsmodels).
The scripts read the data directly from the course repository, so an internet connection is needed. From the repository root:

```
pip install pandas numpy matplotlib scipy statsmodels
python code/q1_indices.py
python code/q2_correlations.py
python code/q3_costa_rica.py
python code/q4_trajectories.py
```

`code/common.py` loads the data and builds the two samples. The cross-section has **137 countries** (each indicator's latest value 2019–2024, all eight present). The panel has **141 countries** (Maddison 1950–2022, complete, without RUS, SUN, CSK, YUG). Both counts are checked with `assert`. Every figure is saved as SVG in `figures/`.

---

## Question 1: Ranking the world three ways

![Figure 1](figures/fig1_slopegraph.svg)

| Country | I1 | I2 | I3 |
|---|---:|---:|---:|
| **Costa Rica** | **58** | **58** | **61** |
| Lebanon | 79 | 78 | 88 |
| Bangladesh | 111 | 110 | 112 |
| Poland | 33 | 32 | 33 |
| South Africa | 105 | 101 | 102 |
| Pakistan | 116 | 117 | 128 |

**Focus country (Costa Rica): I1 = 58, I2 = 58, I3 = 61.**

Changing the indicators moved my countries more. From I1 to I2 their ranks moved 1.3 places on average (at most 4, South Africa); from I1 to I3 they moved 4.7, with Pakistan falling 12 places and Lebanon 9. The five original indicators are strongly correlated (Spearman 0.72 to 0.88 in absolute value), so a country high on one is usually high on all. The geometric mean only punishes uneven profiles, and most profiles are fairly even, so ranks hardly move. Women's labor force participation is almost unrelated to the others, so adding it brings new information and pushes down countries where it is low, such as Pakistan and Lebanon. Caveat: a league table is not a precise measure of development. Ranks depend on the indicators, goalposts and formula chosen, and gaps of a few places mean little.
## Question 2: How the indicators move together

![Figure 2a](figures/fig2a_heatmap.svg)

![Figure 2b](figures/fig2b_profiles.svg)

**Least correlated indicator: women's labor force participation (`lfp_female`).**

(i) Women's labor force participation: its average absolute Spearman correlation with the other seven is 0.04, against 0.56 to 0.70 for the rest. An index that includes it mixes two different things, so its result depends heavily on that indicator's weight. (ii) South Africa breaks the pattern. Life expectancy and GDP per capita are strongly linked (r = 0.86), yet South Africa is at the 34th percentile on income but only the 13th on life expectancy, and its tertiary enrollment score (0.24) is far below the world median (0.54). (iii) I chose small multiples because each country's shape, and its distance from the world median, is easy to see. Comparing two countries on one indicator is harder, since their bars sit in different panels.
## Question 3: One country, four views

![Figure 3](figures/fig3_costa_rica.svg)

**Base year: 1950. Average annual growth of GDP per capita, 1950–2022: 2.22%.**

(i) Panel (b), the log axis. On a linear axis the same percentage growth looks steeper at higher income, so recent decades look faster than the 1950s. On a log axis equal distances mean equal growth rates, so the slope is the growth rate: steady growth until 1979, a sharp fall in 1980–82, slower growth afterwards. (ii) I chose 1950, the first year, so every value reads as a multiple of the starting level: 495 in 2022 means about five times the 1950 income. Another base year only rescales the line. Its shape stays the same, but the numbers change, and a low base such as 1982, the bottom of the debt crisis, would make later growth look larger. (iii) In 2018–2022 the centred moving average stops in 2020, because it needs two later years, and its last values include the 2020 fall. The HP trend runs to 2022, but with no future data at the end it bends towards the last observations (the end-point problem) and would be revised as new years arrive.
## Question 4: My countries among the world's trajectories

![Figure 4a](figures/fig4a_trajectories.svg)

![Figure 4b](figures/fig4b_event_time.svg)

![Figure 4c](figures/fig4c_sigma.svg)

| Country | Doubling year |
|---|---:|
| **Costa Rica** | **1972** |
| Lebanon | 1972 |
| Bangladesh | 2004 |
| Poland | 1972 |
| South Africa | 2002 |
| Pakistan | 1983 |

**Focus country doubling year: 1972. Standard deviation of ln GDP per capita across my six countries: 0.72 in 1950 and 0.69 in 2022** (sample standard deviation, n − 1).

(i) My six countries converged slightly: the standard deviation of log GDP per capita fell from 0.72 in 1950 to 0.69 in 2022. The path was not smooth. They spread apart until 1973 (peak 1.02), with Lebanon and Poland far ahead of Bangladesh and Pakistan, then drew closer as Bangladesh and Pakistan grew and Lebanon collapsed. The world diverged: its standard deviation rose from 0.94 to 1.27. (ii) Figure 4b lines countries up by their own growth stage, not the calendar. It shows what followed each first doubling: Bangladesh grew 2.7 times in 18 years, while Lebanon fell to a third of its level within four years, in its civil war. In Figure 4a these paths are lost among 141 lines and different dates. (iii) With six countries, one country can move the statistic, as Lebanon's collapse or Bangladesh's rise does. The group was not chosen at random either, so it says nothing about convergence in general.