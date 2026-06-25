import numpy as np
import yfinance as yf

from src.config import (
    DEFAULT_BENCHMARK,
    DEFAULT_START_DATE,
    DEFAULT_END_DATE,
    DEFAULT_INVESTMENT,
)


def backtest_portfolio(
    close_prices,
    weights,
    initial_investment=DEFAULT_INVESTMENT
):
    """
    Simulates how an optimized portfolio would have performed historically.
    """

    returns = close_prices.pct_change().dropna()

    weights_array = np.array(
        list(weights.values())
    )

    portfolio_returns = returns @ weights_array

    portfolio_growth = (
        1 + portfolio_returns
    ).cumprod()

    portfolio_value = (
        portfolio_growth *
        initial_investment
    )

    return portfolio_value


def equal_weight_portfolio(
    close_prices,
    initial_investment=DEFAULT_INVESTMENT
):
    """
    Simulates a portfolio where the investment is divided equally
    among all selected stocks.
    """

    returns = close_prices.pct_change().dropna()

    n_assets = len(close_prices.columns)

    equal_weights = np.ones(n_assets) / n_assets

    portfolio_returns = returns @ equal_weights

    growth = (
        1 + portfolio_returns
    ).cumprod()

    portfolio_value = (
        growth *
        initial_investment
    )

    return portfolio_value


def get_benchmark_data(
    ticker=DEFAULT_BENCHMARK,
    start_date=DEFAULT_START_DATE,
    end_date=DEFAULT_END_DATE
):
    """
    Downloads benchmark index data
    (default: S&P 500).
    """

    benchmark = yf.download(
        ticker,
        start=start_date,
        end=end_date,
        auto_adjust=True
    )

    return benchmark["Close"]


def benchmark_growth(
    benchmark_prices,
    initial_investment=DEFAULT_INVESTMENT
):
    """
    Calculates benchmark portfolio growth.
    """

    returns = benchmark_prices.pct_change().dropna()

    growth = (
        1 + returns
    ).cumprod()

    portfolio_value = (
        growth *
        initial_investment
    )

    return portfolio_value.squeeze()