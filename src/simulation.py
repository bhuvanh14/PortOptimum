import numpy as np
import pandas as pd
from src.config import (
    DEFAULT_INVESTMENT,
    MONTE_CARLO_SIMULATIONS,
    MONTE_CARLO_DAYS,
)


def monte_carlo_simulation(
        portfolio_returns,
        initial_investment=DEFAULT_INVESTMENT,
        num_simulations=MONTE_CARLO_SIMULATIONS,
        num_days=MONTE_CARLO_DAYS):
    """
    Runs a Monte Carlo simulation to forecast potential future portfolio values over a given timeframe (default: 252 trading days/1 year).
    Instead of relying on a single average return, it uses the historical mean and historical volatility (standard deviation) 
    to generate thousands of random, normally-distributed daily returns. It then compounds these daily returns to create 
    a unique price path for each simulation. By running this process 1,000 times, it outputs a wide matrix of possible 
    future outcomes, allowing us to accurately estimate the best-case, worst-case, and median future values of the portfolio.
    """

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