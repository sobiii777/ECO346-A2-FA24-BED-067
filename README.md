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

For my countries, changing the indicators mattered much more than changing the formula. Going from I1 to I2 (arithmetic to geometric mean), the ranks barely moved, only about one place on average. But going from I1 to I3 (adding women's labor force participation), they moved almost five places on average. Pakistan dropped 12 places and Lebanon dropped 9. I think the reason is that the first five indicators are highly correlated with each other, so most countries do similarly well or badly on all of them, and the geometric mean has little to punish. Women's participation is almost unrelated to the others, so it actually adds new information and pulls down countries where it is low. One caveat: a single ranking is not a precise measure of development, because it depends on the choices behind it, and a difference of a few places doesn't mean much.
## Question 2: How the indicators move together

![Figure 2a](figures/fig2a_heatmap.svg)

![Figure 2b](figures/fig2b_profiles.svg)

**Least correlated indicator: women's labor force participation (`lfp_female`).**

(i) Women's labor force participation is the least correlated. Its average correlation with the other indicators is only about 0.04, while the rest are around 0.6 to 0.7. So an index that includes it is really mixing two different things, and the result depends a lot on how much weight that one indicator gets. (ii) South Africa doesn't follow the pattern. Income and life expectancy usually go together (r = 0.86), but South Africa is around the 34th percentile on income and only the 13th on life expectancy. Its tertiary enrollment is also well below the world median. (iii) I used small multiples because it's easy to see each country's overall shape and how far it is from the world median. The downside is that comparing two countries on the same indicator is harder, since they are in separate panels.
## Question 3: One country, four views

![Figure 3](figures/fig3_costa_rica.svg)

**Base year: 1950. Average annual growth of GDP per capita, 1950–2022: 2.22%.**

(i) The log axis in panel (b) gives the truer picture. On the linear axis the same growth rate looks steeper when income is higher, so recent years look much faster than the 1950s even when they weren't. On a log axis the slope shows the growth rate directly, so different periods can be compared fairly. (ii) I chose 1950 because it's the first year of the data, so every value shows how many times bigger income is than at the start. By 2022 the index is 495, so income is about five times its 1950 level. A different base year wouldn't change the shape of the line, only the numbers. For example, using 1982, the low point of the debt crisis, would make later growth look bigger. (iii) The moving average stops in 2020 because it needs two years after each point, and its last values include the COVID drop. The HP trend goes on to 2022, but at the end it has no future data to balance it, so it gets pulled toward the last few years and could change when new data comes in.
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

(i) My six countries converged a little. The standard deviation of log GDP per capita went from 0.72 in 1950 to 0.69 in 2022. But it wasn't a straight line: they spread apart until about 1973, when Lebanon and Poland were far ahead of Bangladesh and Pakistan, and then came closer as Bangladesh and Pakistan grew and Lebanon fell apart. The world as a whole did the opposite and diverged, from 0.94 to 1.27. (ii) Figure 4b lines up the countries by when they doubled their income, not by calendar year, so you can compare what happened after. Bangladesh kept growing fast, about 2.7 times in 18 years, while Lebanon dropped to about a third of its level within four years because of the civil war. In 4a this is hard to see among all the lines. (iii) With only six countries, one country can change the result a lot, like Lebanon's collapse. These six also weren't picked randomly, so we can't say anything general about convergence from them.