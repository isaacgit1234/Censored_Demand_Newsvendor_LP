import numpy as np
from scipy.optimize import linprog

d = np.array([20, 30, 40, 60, 80, 100])     # demand levels

#q is the quantity produced, D is the actual demand
def profit(q, D):
    return 5*min(D, q) - 2*q - 2*max(D - q, 0)      # price 5, cost 2, unmet demand penalty 2

# equality constraints on the probabilities p (estimated from historical data)
# p(n) = probability of demand being n
A_eq = [[1, 0, 0, 0, 0, 0],         # p(20) = 0.3
        [0, 1, 0, 0, 0, 0],         # p(30) = 0.4
        [0, 0, 1, 1, 1, 1]]         # p(40) + p(60) + p(80) + p(100) = 0.3

# RHS of the equality constraints
B_eq = [0.3, 0.4, 0.3]  

def worst_case(q):
    c = [profit(q, D_i) for D_i in d]  
    res = linprog(c, A_eq=A_eq, b_eq=B_eq, bounds=(0, None), method='highs')
    return res.fun, res.x

qs = range(20, 101, 5)  # possible production quantities from 20 to 100 in steps of 5
floors = [worst_case(q)[0] for q in qs]
best = qs[int(np.argmax(floors))]  # find the production quantity that maximizes the worst-case profit
print(best, max(floors))  # print the best production quantity and the corresponding worst-case profit
