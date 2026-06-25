import pandas as pd


def load_data(filepath):
    """
    Load stock data from CSV
    """

    data = pd.read_csv(
        filepath,
        header=[0, 1],
        index_col=0,
        parse_dates=True
    )

    return data


def get_close_prices(data):
    """
    Extract Close prices only
    """

    return data["Close"]


def calculate_daily_returns(close_prices):
    """
    Calculate percentage daily returns
    """

    returns = close_prices.pct_change()

    return returns.dropna()