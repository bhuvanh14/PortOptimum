from pypfopt import expected_returns
from pypfopt import risk_models
from pypfopt import EfficientFrontier
import numpy as np

def generate_frontier(close_prices):
    """
    Generates data points to plot the Efficient Frontier (Risk vs. Return).
    """
    
    # Calculate expected annualized returns from historical data
    mu = expected_returns.mean_historical_return(
        close_prices
    )

    # Calculate the covariance matrix (how assets move together)
    S = risk_models.sample_cov(
        close_prices
    )

    risks = []
    returns = []

    # Simulate 500 random portfolio allocations
    for _ in range(500):

        # Generate random weights for each asset in the portfolio
        weights = np.random.random(
            len(mu)
        )

        # Normalize the weights so they exactly sum up to 1.0 (100%)
        weights /= np.sum(weights)

        # Calculate portfolio return (Weights * Expected Returns)
        portfolio_return = np.dot(
            weights,
            mu
        )

        # Calculate portfolio volatility/risk (Square root of Variance)
        # Formula: sqrt(Weights transposed * Covariance Matrix * Weights)
        portfolio_risk = np.sqrt(
            np.dot(
                weights.T,
                np.dot(S, weights)
            )
        )

        # Store the results for this random portfolio
        returns.append(
            portfolio_return
        )

        risks.append(
            portfolio_risk
        )

    return risks, returns