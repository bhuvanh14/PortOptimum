import numpy as np
from src.config import VAR_CONFIDENCE

def calculate_var(
    returns,
    confidence=VAR_CONFIDENCE):
    """
    Calculates Historical Value at Risk (VaR).
    Tells us the maximum expected loss over a specific timeframe at a given confidence level.
    """
    # If confidence is 0.95, we are looking for the 5th percentile of historical returns.
    # This means that 95% of the time, daily losses will not exceed this percentage.
    # It answers: "What is the worst I can expect to lose on a normal bad day?"
    return np.percentile(
        returns,
        (1 - confidence) * 100
    )


def calculate_max_drawdown(close_prices):
    """
    Calculates the Maximum Drawdown.
    This measures the largest single drop from a historical peak to a trough, 
    representing the absolute worst-case scenario an investor would have experienced.
    """
    # Normalize the stock prices to show cumulative growth starting from a baseline of 1.0
    cumulative = (
        close_prices /
        close_prices.iloc[0]
    )

    # Continuously track the highest peak the portfolio has reached up to each specific day
    rolling_max = cumulative.cummax()

    # Calculate the percentage drop from that rolling peak for every single day
    drawdown = (
        cumulative - rolling_max
    ) / rolling_max

    # Extract the absolute lowest value (the most extreme negative percentage drop)
    return drawdown.min().min()


def calculate_portfolio_returns(
        returns,
        weights
):
    """
    Calculates the aggregate daily return of the entire combined portfolio.
    """
    # Convert the dictionary of target weights into a numpy array for calculation
    weights_array = np.array(
        list(weights.values())
    )

    # Use matrix multiplication (the @ operator) to multiply the daily returns of 
    # each individual stock by its assigned weight in the portfolio
    portfolio_returns = (
        returns @ weights_array
    )

    return portfolio_returns