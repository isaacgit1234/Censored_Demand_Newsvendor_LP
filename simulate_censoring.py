import numpy as np
import matplotlib.pyplot as plt

def simulate(n = 1000, true_mean = 60, q_hist = 60, seed = 42):
    rng = np.random.default_rng(seed)
    demand = rng.poisson(true_mean, n)
    sales = np.minimum(demand, q_hist)
    return demand, sales

if __name__ == "__main__":
    N_DAYS = 1000
    TRUE_MEAN = 60
    Q_HIST = 60

    demand, sales = simulate(n = N_DAYS, true_mean = TRUE_MEAN, q_hist = Q_HIST)
    sold_out = demand >= Q_HIST
    n_sold_out = sold_out.sum()
    bias = sales.mean() - demand.mean()

    print(f"true mean demand        : {TRUE_MEAN}")
    print(f"sample mean demand      : {demand.mean():.3f}")
    print(f"naive mean sales        : {sales.mean():.3f}")
    print(f"sold out days           : {n_sold_out} of {len(demand)} days")
    print(f"bias (sales - demand)   : {bias:.3f}")
    print(f"days demand > sales     : {np.sum(demand > sales)}")

    # bins centred on whole numbers: the bar for 60 spans 59.5 to 60.5
    bins = np.arange(demand.min(), demand.max() + 2) - 0.5

    fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(8, 7))

    # top panel: the truth
    ax1.hist(demand, bins=bins, color="tab:blue", alpha=0.85)
    ax1.axvline(Q_HIST, linestyle="--", color="k")
    ax1.set_title("True demand (hidden in real life)")
    ax1.set_ylabel("days")

    # bottom panel: what the data shows
    ax2.hist(sales, bins=bins, color="tab:orange", alpha=0.85)
    ax2.axvline(Q_HIST, linestyle="--", color="k", label=f"q_hist = {Q_HIST}")
    ax2.set_title("Recorded sales = min(demand, q_hist)")
    ax2.set_xlabel("units per day")
    ax2.set_ylabel("days")
    ax2.set_ylim(0, n_sold_out * 1.2)
    ax2.annotate(f"{n_sold_out} sold-out days\npile up at {Q_HIST}",
                 xy=(Q_HIST, n_sold_out),
                 xytext=(Q_HIST + 8, n_sold_out * 0.85),
                 arrowprops=dict(arrowstyle="->"))
    ax2.legend(loc="upper left")

    fig.suptitle(f"Censoring hides demand above q_hist "
                 f"(naive bias = {bias:.2f} units/day)")
    fig.tight_layout()
    fig.savefig("censoring.png", dpi=150)    # save first
    plt.show()                               # then display