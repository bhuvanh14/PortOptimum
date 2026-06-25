
from dataclasses import dataclass
import pandas as pd
# ---------------------------------------------------------------------------
# Data-transfer objects (plain dataclasses — no UI coupling)
# ---------------------------------------------------------------------------

@dataclass
class PortfolioMetrics:
    """High-level performance metrics returned by the optimizer."""
    expected_return: float
    volatility: float
    sharpe_ratio: float


@dataclass
class RiskMetrics:
    """Value-at-Risk and maximum drawdown."""
    var_95: float
    max_drawdown: float


@dataclass
class BacktestResult:
    """Time-series results for three strategies + their terminal values."""
    optimized_series: pd.Series
    equal_weight_series: pd.Series
    benchmark_series: pd.Series
    final_optimized: float
    final_equal: float
    final_benchmark: float


@dataclass
class MonteCarloResult:
    """Simulation paths and summary statistics."""
    simulation_df: pd.DataFrame          # shape: (days, n_simulations)
    best_case: float
    median_case: float
    worst_case: float


@dataclass
class PortfolioResult:
    """
    Aggregated result object returned by run_portfolio_pipeline().
    The UI layer destructures this to build charts and metrics.
    """
    # Inputs (echoed back for convenience)
    tickers: list[str]
    investment: float

    # Optimization
    weights: dict[str, float]
    weights_df: pd.DataFrame             # columns: Stock, Weight, Investment
    metrics: PortfolioMetrics

    # Risk
    risk: RiskMetrics
    portfolio_growth: pd.Series          # cumulative growth index (starts at 1)

    # Efficient frontier
    frontier_risks: list[float]
    frontier_returns: list[float]

    # Backtesting
    backtest: BacktestResult

    # Monte Carlo
    monte_carlo: MonteCarloResult
