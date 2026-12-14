# Censored_Demand_Newsvendor_LP

Small learning project (December 2026): choosing a production quantity when demand is censored by stockouts, using a linear program that maximises the worst-case expected profit. It was built in December 2026 as a learning exercise and is not a reproduction of the Chen, Simchi-Levi and Xiong method.

## The problem
A shop produces q units per day. Price is 5, cost is 2 per unit produced, and every unit of unmet demand costs a penalty of 2. On days when the shop sells out, the data only shows that demand was *at least* the stock level, not how high it was. The data therefore does not pin down the demand distribution (partial identification), yet a production quantity still has to be chosen.

## Files
- `Censored_Demand_Newsvendor_LP.py`: `profit(q, demand)` plus a toy model with six demand levels.
- `simulate_censoring.py`: simulates Poisson demand and the recorded sales = min(demand, stock), and plots the censoring (`censoring.png`).
- `lp_from_data.py`: builds the LP from the censored sales and finds the robust quantity.
- `compare_policies.py`: compares a naive quantity with the robust one and saves `compare_policies.png`.

## Method
1. **Toy model.** Six demand levels (20 to 100). Observed frequencies are treated as constraints, and the share of sold-out days is left free to move across the high demand levels. For each quantity produced, an LP finds the demand distribution with the lowest expected profit. Result: best quantity 55, worst-case expected profit 35.5.
2. **Simulated data.** 1000 days of Poisson(60) demand, stock level 60 (about half of the days sell out: 495 of 1000). Naive mean sales is 56.83 against a true sample mean demand of 59.90, a bias of -3.07 units per day.
3. **LP from the data.** Demand levels 0 to 120. For each demand below 60, the probability is fixed to its observed frequency. For demand of 60 or more, only the total share (0.495) is known, and the LP can place it anywhere in 60 to 120. For each quantity produced, the LP finds the worst case. The robust quantity is the one with the best worst case: **77, with worst-case expected profit 129.64**.
4. **Comparison.** The naive policy takes the 5/7 quantile of recorded sales (5/7 comes from underage cost 5 and overage cost 2). Because sales are capped at 60, the naive quantity cannot exceed 60.

## Results
Expected profit per day, scored against the true Poisson(60) demand and against the worst case consistent with the data:

| Quantity produced | Policy | Expected profit (true demand) | Worst-case expected profit |
|---|---|---|---|
| 60 | naive | 158.40 | 104.74 |
| 64 | best under true demand | 161.37 | 110.59 |
| 77 | robust | 145.64 | 129.64 |

![Naive vs robust](compare_policies.png)

The robust quantity is not better under the true demand: it gives up about 13 units of profit per day compared with the naive one. In return it raises the guaranteed floor by about 25 units, so it works as insurance against the sold-out days having been high-demand days.

## Limitations
- **The robust quantity is driven by the demand ceiling `D_MAX` (120 here), an assumption chosen by me, not by the data.** On sold-out days the two worst cases are demand at 60 and demand at `D_MAX`, and the robust quantity balances them at about (300 + 2 x `D_MAX`) / 7, which gives 77 for `D_MAX` = 120. A higher ceiling gives a higher robust quantity.
- The observed frequencies are treated as exact equalities, even though n = 1000 days. There is no sampling error, and demand levels never observed below 60 get probability 0.
- Poisson demand is a clean textbook shape. Real demand is usually more spread out.
- Days are treated as independent and identically distributed, with one fixed stock level. A day with demand exactly 60 is treated as censored.
- The LP's dual values are shadow prices of the data constraints. Each frequency row's dual equals the profit on that demand level, and the sold-out row's dual equals the lowest profit among demand levels at or above the production quantity of the past days. This shows that the guarantee depends mainly on where the unobserved sold-out days are placed. At q = 77 the sold-out share's dual is 145, the profit at demand = D_MAX = 120.

## Run
`pip install numpy scipy matplotlib`

- `python simulate_censoring.py` draws the censoring plot.
- `python lp_from_data.py` prints `77 129.64`.
- `python compare_policies.py` prints the comparison table and saves the plot.
