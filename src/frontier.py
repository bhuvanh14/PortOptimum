from pypfopt import expected_returns
from pypfopt import risk_models
from pypfopt import EfficientFrontier

import numpy as np


def generate_frontier(close_prices):

    mu = expected_returns.mean_historical_return(
        close_prices
    )

    S = risk_models.sample_cov(
        close_prices
    )

    risks = []
    returns = []

    for _ in range(500):

        weights = np.random.random(
            len(mu)
        )

        weights /= np.sum(weights)

        portfolio_return = np.dot(
            weights,
            mu
        )

        portfolio_risk = np.sqrt(
            np.dot(
                weights.T,
                np.dot(S, weights)
            )
        )

        returns.append(
            portfolio_return
        )

        risks.append(
            portfolio_risk
        )

    return risks, returns