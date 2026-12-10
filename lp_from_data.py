import numpy as np
from scipy.optimize import linprog
from simulate_censoring import simulate
from Censored_Demand_Newsvendor_LP import profit

n, q_hist, D_max = 1000, 60, 120
demand, sales = simulate(n=n, true_mean=60, q_hist=q_hist, seed=42)

support = np.arange(0, D_max + 1)
# counts[d] count how many days has d value in sales, for d = 0, 1, ..., q_hist
# sales is capped at q_hist, since sales = min(demand, q_hist)
counts = np.bincount(sales, minlength=q_hist + 1)

A_eq, b_eq = [], []
# List out the probabilities for the uncensored values (demand < q_hist)
for d in range(q_hist):
    row = np.zeros(len(support))
    row[d] = 1
    A_eq.append(row)
    b_eq.append(counts[d] / n)

# Sum up the probabilities for the censored values (demand >= q_hist)
row = np.zeros(len(support))
row[q_hist:] = 1
A_eq.append(row)    
b_eq.append(counts[q_hist] / n)

A_eq = np.array(A_eq)
b_eq = np.array(b_eq)

def worst_case(q):
    c = [profit(q, d_i) for d_i in support]  
    res = linprog(c, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method='highs')
    return res.fun, res.x

qs = range(0, D_max + 1)  # possible production quantities from 0 to D_max
floors = [worst_case(q)[0] for q in qs]
best = qs[int(np.argmax(floors))]  # find the production quantity that maximizes the worst-case profit
print(best, max(floors))  # print the best production quantity and the corresponding worst-case profit