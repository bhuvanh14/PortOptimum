"""
dashboard/components/charts.py
------------------------------
Reusable Plotly chart components for the Smart Portfolio Optimizer.

These functions ONLY create and return Plotly figures.
They contain no Streamlit code.
"""

import plotly.express as px
import plotly.graph_objects as go


def create_allocation_chart(weights_df):
    """
    Portfolio allocation pie chart.
    """

    fig = px.pie(
        weights_df,
        values="Weight",
        names="Stock",
        title="Portfolio Allocation",
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label",
    )

    fig.update_layout(
        legend_title="Stocks",
        template="plotly_white",
    )

    return fig


def create_growth_chart(portfolio_growth):
    """
    Historical portfolio growth.
    """

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=portfolio_growth.index,
            y=portfolio_growth,
            mode="lines",
            name="Portfolio",
            line=dict(width=3),
        )
    )

    fig.update_layout(
        title="Portfolio Growth",
        xaxis_title="Date",
        yaxis_title="Portfolio Value",
        template="plotly_white",
        hovermode="x unified",
    )

    return fig


def create_frontier_chart(risks, returns):
    """
    Efficient Frontier chart.
    """

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=risks,
            y=returns,
            mode="markers",
            marker=dict(
                size=7,
            ),
            name="Portfolios",
        )
    )

    fig.update_layout(
        title="Efficient Frontier",
        xaxis_title="Risk",
        yaxis_title="Expected Return",
        template="plotly_white",
        hovermode="closest",
    )

    return fig


def create_backtest_chart(backtest):
    """
    Compare Optimized Portfolio vs Equal Weight vs Benchmark.
    """

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=backtest.optimized_series.index,
            y=backtest.optimized_series,
            mode="lines",
            name="Optimized Portfolio",
            line=dict(width=3),
        )
    )

    fig.add_trace(
        go.Scatter(
            x=backtest.equal_weight_series.index,
            y=backtest.equal_weight_series,
            mode="lines",
            name="Equal Weight Portfolio",
        )
    )

    fig.add_trace(
        go.Scatter(
            x=backtest.benchmark_series.index,
            y=backtest.benchmark_series,
            mode="lines",
            name="Benchmark",
        )
    )

    fig.update_layout(
        title="Portfolio Backtest",
        xaxis_title="Date",
        yaxis_title="Portfolio Value",
        template="plotly_white",
        hovermode="x unified",
    )

    return fig


def create_monte_carlo_chart(monte_carlo):
    """
    Monte Carlo Simulation chart.
    """

    fig = go.Figure()

    simulations = monte_carlo.simulation_df

    for i in range(min(100, simulations.shape[1])):
        fig.add_trace(
            go.Scatter(
                y=simulations.iloc[:, i],
                mode="lines",
                showlegend=False,
                line=dict(width=1),
            )
        )

    fig.update_layout(
        title="Monte Carlo Simulation",
        xaxis_title="Trading Days",
        yaxis_title="Portfolio Value",
        template="plotly_white",
        hovermode="closest",
    )

    return fig