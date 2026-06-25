import numpy as np
import pandas as pd

def monte_carlo_simulation(
        portfolio_returns,
        initial_investment=100000,
        num_simulations=1000,
        num_days=252):
    

    mean_return = portfolio_returns.mean()
    volatility = portfolio_returns.std()

    simulations = np.zeros(
        (num_days, num_simulations)
    )

    for i in range(num_simulations):

        prices = [initial_investment]

        for _ in range(num_days):

            daily_return = np.random.normal(
                mean_return,
                volatility
            )

            next_price = (
                prices[-1] *
                (1 + daily_return)
            )

            prices.append(next_price)

        simulations[:, i] = prices[1:]

    return pd.DataFrame(simulations)

