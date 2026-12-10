import numpy as np
from scipy.optimize import linprog
from simulate_censoring import simulate

n, q_hist, D_max = 1000, 60, 120
demand, sales = simulate(n=n, true_mean=60, q_hist=q_hist, seed=42)

support = np.arange(0, D_max + 1)
# counts[d] count how many days has d value in sales, for d = 0, 1, ..., q_hist
# sales is capped at q_hist, since sales = min(demand, q_hist)
counts = np.bincount(sales, minlength=q_hist + 1)

A_eq, b_eq = [], []
# List out the probabilities for the uncensored values (demand < q_hist)
# P_20 = 0.3, P_30 = 0.4 
for d in range(q_hist):
    row = np.zeros(len(support))
    row[d] = 1
    A_eq.append(row)
    b_eq.append(counts[d] / n)

# Sum up the probabilities for the censored values (demand >= q_hist)
# P_40 + P_60 + P_80 + P_100 = 0.3
row = np.zeros(len(support))
row[q_hist:] = 1
A_eq.append(row)    
b_eq.append(counts[q_hist] / n)

A_eq = np.array(A_eq)
b_eq = np.array(b_eq)