from pypfopt import EfficientFrontier
from pypfopt import risk_models
from pypfopt import expected_returns
import pandas as pd
from src.config import RISK_FREE_RATE

def optimize_portfolio(close_prices):
    """
    Finds the optimal portfolio allocation to maximize the Sharpe Ratio 
    (the best possible return for a given level of risk).
    """
    # Calculate the expected annualized returns based on historical data
    mu = expected_returns.mean_historical_return(close_prices)

    # Calculate the covariance matrix (how much the stocks vary and correlate)
    S = risk_models.sample_cov(close_prices)

    # Initialize the Efficient Frontier mathematical model with our return and risk data
    ef = EfficientFrontier(mu, S)

    # Run the optimization algorithm to find weights that maximize the Sharpe Ratio
    ef.max_sharpe()

    # Clean up the output (rounds extremely tiny, impractical weights down to 0%)
    weights = ef.clean_weights()

    # Retrieve the expected return, annual volatility, and Sharpe Ratio for this portfolio
    performance = ef.portfolio_performance(
    risk_free_rate=RISK_FREE_RATE,
    verbose=False,)

    return weights, performance


def save_weights(weights):
    """
    Saves the optimized portfolio weights to a CSV file for the dashboard or later use.
    """
    # Convert the weights dictionary into a structured Pandas DataFrame
    df = pd.DataFrame(
        weights.items(),
        columns=["Stock", "Weight"]
    )

    # Export to the processed data folder, ensuring we don't save the row index numbers
    df.to_csv(
        "data/processed/optimal_weights.csv",
        index=False
    )