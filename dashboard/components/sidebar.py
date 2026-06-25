import streamlit as st
import pandas as pd
from pathlib import Path
from src.config import DEFAULT_INVESTMENT, DEFAULT_TICKERS



def render_sidebar():
    """
    Renders the configuration control panel.
    Returns:
        stocks (comma-separated tickers),
        investment,
        optimize_button
    """

    # Load stock database

    stocks_file = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "raw"
    / "stocks.csv"
)


    stocks_df = pd.read_csv(stocks_file)

    # Create display names
    stocks_df["Display"] = (
        stocks_df["Company"] + " (" + stocks_df["Ticker"] + ")"
    )

    # Default selected stocks
    default_display = []

    for ticker in DEFAULT_TICKERS:
        match = stocks_df.loc[
            stocks_df["Ticker"] == ticker,
            "Display"
        ]

        if not match.empty:
            default_display.append(match.iloc[0])

    with st.sidebar:

        st.markdown("##  Portfolio Configuration")

        st.caption(
            "Select assets and configure your portfolio."
        )

        st.divider()

        # ----------------------------
        # STOCK SELECTION
        # ----------------------------
        selected_stocks = st.multiselect(
            "Select Stocks",
            options=stocks_df["Display"].tolist(),
            default=default_display,
            help="Search by company name or ticker.",
        )
        st.write(f"Database contains {len(stocks_df)} stocks.")

        # Convert display names back to ticker symbols
        tickers = []

        for stock in selected_stocks:

            ticker = stock.split("(")[-1].replace(")", "")

            tickers.append(ticker)

        st.divider()

        # ----------------------------
        # INVESTMENT
        # ----------------------------
        investment = st.number_input(
            "Investment Amount (₹)",
            min_value=1000,
            value=DEFAULT_INVESTMENT,
            step=1000,
        )

        st.divider()

        st.markdown("### Optimization")

        st.caption("Objective: Maximum Sharpe Ratio")
        st.caption("Risk Free Rate: 2%")

        st.divider()

        optimize_button = st.button(
            " Optimize Portfolio",
            use_container_width=True,
        )

    return ",".join(tickers), investment, optimize_button

