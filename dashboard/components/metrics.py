"""
dashboard/components/metrics.py
-------------------------------
Reusable Streamlit metric components.

These functions ONLY render metrics.
No calculations should be performed here.
"""

import streamlit as st


def render_portfolio_metrics(result):
    """
    Portfolio performance metrics.
    """

    st.subheader("Portfolio Performance")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Expected Return",
            f"{result.metrics.expected_return:.2%}",
        )

    with col2:
        st.metric(
            "Volatility",
            f"{result.metrics.volatility:.2%}",
        )

    with col3:
        st.metric(
            "Sharpe Ratio",
            f"{result.metrics.sharpe_ratio:.2f}",
        )


def render_risk_metrics(result):
    """
    Risk analysis metrics.
    """

    st.subheader("Risk Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "95% Value at Risk",
            f"{result.risk.var_95:.2%}",
        )

    with col2:
        st.metric(
            "Maximum Drawdown",
            f"{result.risk.max_drawdown:.2%}",
        )


def render_backtest_metrics(backtest):
    """
    Backtest comparison metrics.
    """

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Optimized Final Value",
            f"₹{backtest.final_optimized:,.0f}",
        )

    with col2:
        st.metric(
            "Equal Weight Final Value",
            f"₹{backtest.final_equal:,.0f}",
        )

    with col3:
        st.metric(
            "Benchmark Final Value",
            f"₹{backtest.final_benchmark:,.0f}",
        )


def render_monte_carlo_metrics(monte_carlo):
    """
    Monte Carlo summary metrics.
    """

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Best Case",
            f"₹{monte_carlo.best_case:,.0f}",
        )

    with col2:
        st.metric(
            "Median Case",
            f"₹{monte_carlo.median_case:,.0f}",
        )

    with col3:
        st.metric(
            "Worst Case",
            f"₹{monte_carlo.worst_case:,.0f}",
        )