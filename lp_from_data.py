import numpy as np
from scipy.optimize import linprog

from simulate_censoring import simulate
from Censored_Demand_Newsvendor_LP import profit

N, Q_HIST, D_MAX = 1000, 60, 120

def build_constraints(sales, q_hist=Q_HIST, d_max=D_MAX):
    n = len(sales)
    # counts[d] = number of days with sales value d, for d = 0, 1, ..., q_hist
    # sales is capped at q_hist, since sales = min(demand, q_hist)
    counts = np.bincount(sales, minlength=q_hist + 1)

    A_eq = np.zeros((q_hist + 1, d_max + 1))
    b_eq = np.zeros(q_hist + 1)
    # uncensored days (demand < q_hist): pin p(d) to the data
    for d in range(q_hist):
        A_eq[d, d] = 1
        b_eq[d] = counts[d] / n
    # censored days (demand >= q_hist): only the total share is known
    A_eq[q_hist, q_hist:] = 1
    b_eq[q_hist] = counts[q_hist] / n
    return A_eq, b_eq


def worst_case(q, A_eq, b_eq, d_max=D_MAX):
    """Minimise expected profit over every distribution that fits the data."""
    demands = np.arange(d_max + 1)
    c = profit(q, demands)
    return linprog(c, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")


def robust_quantity(A_eq, b_eq, d_max=D_MAX):
    qs = range(0, d_max + 1)  # possible production quantities from 0 to d_max
    floors = [worst_case(q, A_eq, b_eq, d_max).fun for q in qs]
    best = qs[int(np.argmax(floors))]  # quantity that maximizes the worst-case profit
    return best, max(floors)


if __name__ == "__main__":
    demand, sales = simulate(n=N, true_mean=60, q_hist=Q_HIST, seed=42)
    A_eq, b_eq = build_constraints(sales)
    print(*robust_quantity(A_eq, b_eq))  # best quantity and its worst-case profit

    res = worst_case(77, A_eq, b_eq)
    print(res.fun)                             # worst-case profit at q = 77
    print(res.eqlin.marginals[:5])             # duals for demand = 0..4
    print(res.eqlin.marginals[Q_HIST])         # dual of the sold-out-share row
