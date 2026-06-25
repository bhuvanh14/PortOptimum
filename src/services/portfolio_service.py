"""
portfolio_service.py
--------------------
Business logic layer for the Smart Portfolio Optimizer.
No Streamlit (st.*) code lives here — only data fetching,
computation, and result packaging.

Each public function returns plain Python / pandas / numpy
objects so the UI layer (dashboard/app.py) can render them
however it likes.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import pandas as pd

from src.models.portfolio_models import (
    PortfolioMetrics,
    RiskMetrics,
    BacktestResult,
    MonteCarloResult,
    PortfolioResult,
)


from src.config import DEFAULT_BENCHMARK

from src.config import (
    DEFAULT_START_DATE,
    DEFAULT_END_DATE
)

from src.data_loader import download_stock_data
from src.optimizer import optimize_portfolio
from src.preprocessing import calculate_daily_returns
from src.risk_analysis import (
    calculate_var,
    calculate_max_drawdown,
    calculate_portfolio_returns,
)
from src.frontier import generate_frontier
from src.backtester import (
    backtest_portfolio,
    equal_weight_portfolio,
    get_benchmark_data,
    benchmark_growth,
)
from src.simulation import monte_carlo_simulation


# ---------------------------------------------------------------------------
# Individual pipeline steps (kept separate for testability)
# ---------------------------------------------------------------------------

def load_data(tickers: list[str],
              start_date=DEFAULT_START_DATE,
              end_date=DEFAULT_END_DATE) -> pd.DataFrame:
    """Download OHLCV data and return the Close-price DataFrame."""
    data = download_stock_data(
        tickers=tickers,
        start_date=start_date,
        end_date=end_date,
    )
    return data["Close"]


def run_optimization(close_prices: pd.DataFrame
                     ) -> tuple[dict[str, float], PortfolioMetrics]:
    """Return optimal weights and performance metrics."""
    weights, performance = optimize_portfolio(close_prices)
    exp_ret, vol, sharpe = performance
    return weights, PortfolioMetrics(
        expected_return=exp_ret,
        volatility=vol,
        sharpe_ratio=sharpe,
    )


def build_weights_df(weights: dict[str, float],
                     investment: float) -> pd.DataFrame:
    """Turn the weights dict into a display-ready DataFrame."""
    df = pd.DataFrame(weights.items(), columns=["Stock", "Weight"])
    df["Investment"] = df["Weight"] * investment
    return df


def run_risk_analysis(close_prices: pd.DataFrame,
                      weights: dict[str, float]
                      ) -> tuple[RiskMetrics, pd.Series]:
    """
    Compute VaR, max drawdown, and the cumulative portfolio growth series.
    Returns (RiskMetrics, portfolio_growth).
    """
    daily_returns = calculate_daily_returns(close_prices)
    port_returns = calculate_portfolio_returns(daily_returns, weights)

    var_95 = calculate_var(port_returns)
    max_dd = calculate_max_drawdown(close_prices)

    portfolio_growth = (1 + port_returns).cumprod()

    return (
        RiskMetrics(var_95=var_95, max_drawdown=max_dd),
        portfolio_growth,
        port_returns,   # returned so Monte Carlo can reuse it
    )


def run_frontier(close_prices: pd.DataFrame
                 ) -> tuple[list[float], list[float]]:
    """Generate efficient-frontier scatter data (risks, returns)."""
    risks, returns_frontier = generate_frontier(close_prices)
    return risks, returns_frontier


def run_backtest(close_prices: pd.DataFrame,
                 weights: dict[str, float],
                 investment: float) -> BacktestResult:
    """Run optimized, equal-weight, and S&P 500 backtests."""
    optimized_series = backtest_portfolio(close_prices, weights, investment)
    equal_series = equal_weight_portfolio(close_prices, investment)

    benchmark_prices = get_benchmark_data(
    ticker=DEFAULT_BENCHMARK
)
    bench_series = benchmark_growth(benchmark_prices, investment)

    return BacktestResult(
        optimized_series=optimized_series,
        equal_weight_series=equal_series,
        benchmark_series=bench_series,
        final_optimized=float(optimized_series.iloc[-1]),
        final_equal=float(equal_series.iloc[-1]),
        final_benchmark=float(bench_series.iloc[-1]),
    )


def run_monte_carlo(port_returns: pd.Series,
                    investment: float) -> MonteCarloResult:
    """Run 1 000-path Monte Carlo simulation and summarise outcomes."""
    sim_df = monte_carlo_simulation(port_returns, investment)
    final_values = sim_df.iloc[-1]
    return MonteCarloResult(
        simulation_df=sim_df,
        best_case=float(final_values.max()),
        median_case=float(final_values.median()),
        worst_case=float(final_values.min()),
    )


# ---------------------------------------------------------------------------
# Main pipeline entry point
# ---------------------------------------------------------------------------

def run_portfolio_pipeline(tickers: list[str],
                            investment: float) -> PortfolioResult:
    """
    Orchestrate the full pipeline end-to-end.

    Parameters
    ----------
    tickers    : List of ticker symbols, e.g. ["AAPL", "MSFT"]
    investment : Capital to invest (any currency; UI controls the label)

    Returns
    -------
    PortfolioResult dataclass with every artefact the UI needs.
    """
    # 1. Load data
    close_prices = load_data(tickers)

    # 2. Optimise
    weights, metrics = run_optimization(close_prices)
    weights_df = build_weights_df(weights, investment)

    # 3. Risk
    risk_metrics, portfolio_growth, port_returns = run_risk_analysis(
        close_prices, weights
    )

    # 4. Efficient frontier
    frontier_risks, frontier_returns = run_frontier(close_prices)

    # 5. Backtest
    backtest = run_backtest(close_prices, weights, investment)

    # 6. Monte Carlo
    monte_carlo = run_monte_carlo(port_returns, investment)

    return PortfolioResult(
        tickers=tickers,
        investment=investment,
        weights=weights,
        weights_df=weights_df,
        metrics=metrics,
        risk=risk_metrics,
        portfolio_growth=portfolio_growth,
        frontier_risks=frontier_risks,
        frontier_returns=frontier_returns,
        backtest=backtest,
        monte_carlo=monte_carlo,
    )