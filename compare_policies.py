import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson

from Censored_Demand_Newsvendor_LP import profit
from simulate_censoring import simulate
from lp_from_data import build_constraints, worst_case

def true_profit(q, mean = 60):
    demands = np.arange(0, 400)
    return np.sum(poisson.pmf(demands, mean) * profit(q, demands))

if __name__ == "__main__":
    demand, sales = simulate()
    A_eq, b_eq = build_constraints(sales)

    q_naive = int(np.quantile(sales, 5 / 7, method="higher"))
    qs = np.arange(40, 101)
    true_vals = np.array([true_profit(q) for q in qs])
    worst_vals = np.array([worst_case(q, A_eq, b_eq).fun for q in qs])
    q_true_best = int(qs[np.argmax(true_vals)])
    q_robust = int(qs[np.argmax(worst_vals)])

    print(f"{'q':>4} {'true profit':>12} {'worst case':>11}")
    for q in sorted({q_naive, q_true_best, q_robust}):
        print(f"{q:>4} {true_profit(q):>12.2f} {worst_case(q, A_eq, b_eq).fun:>11.2f}")
    print("naive, true best, robust:", q_naive, q_true_best, q_robust)

    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    panels = [(ax[0], true_vals, "Expected profit, true Poisson(60) demand"),
              (ax[1], worst_vals, "Worst-case expected profit consistent with data")]
    for a, vals, title in panels:
        a.plot(qs, vals)
        a.axvline(q_naive, color="red", ls="--", label=f"naive q={q_naive}")
        a.axvline(q_robust, color="green", ls="--", label=f"robust q={q_robust}")
        a.set_title(title)
        a.set_xlabel("quantity produced q")
        a.set_ylabel("profit per day")
        a.legend()
    fig.tight_layout()
    fig.savefig("compare_policies.png", dpi=150)
    plt.show()