import pandas as pd

def calculate_mean_returns(returns):
    """
    Calculates the average (mean) daily return for each stock.
    """
    # .mean() computes the mathematical average of the returns dataframe.
    # In finance, this is used to estimate the expected historical performance 
    # of the individual assets in the portfolio over the given time period.
    return returns.mean()


def calculate_volatility(returns):
    """
    Calculates the historical volatility (risk) of each stock.
    """
    # .std() calculates the standard deviation of the daily returns.
    # In quantitative finance, standard deviation is the primary mathematical 
    # proxy for risk. A higher number means the stock's price swings more 
    # wildly (higher risk).
    return returns.std()


def calculate_correlation_matrix(returns):
    """
    Calculates how the stocks move in relation to one another.
    """
    # .corr() generates a correlation matrix for all columns (stocks).
    # Values range from -1.0 to 1.0.
    #  1.0 = Stocks move in the exact same direction.
    # -1.0 = Stocks move in opposite directions.
    # This is crucial for Modern Portfolio Theory, as you want to combine 
    # stocks with lower correlations to effectively diversify away risk.
    return returns.corr()