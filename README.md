# Censored_Demand_Newsvendor_LP

Small learning project (December 2026): worst-case expected profit for a newsvendor when demand is censored by stockouts, solved as a linear program.

## What it does
- Uses six demand levels (20 to 100) and a profit function with price 5, cost 2 and a penalty of 2 per unit of unmet demand.
- Treats the observed sales frequencies as constraints. Sold-out days only tell us that demand was at least 40, so the split of that 30% is left free.
- For each order quantity, an LP finds the demand distribution with the lowest expected profit. The script then picks the order quantity with the best worst case.

## Results
Best order quantity: 55 with a worst-case expected profit of 35.5.

## Limitations
- Toy model: six demand levels and one fixed stock level.
- The observed frequencies are treated as exact, with no sampling error.
- This is not a reproduction of the Chen, Simchi-Levi and Xiong method.

## Run
`pip install numpy scipy`, then `python Censored_Demand_Newsvendor_LP.py`
