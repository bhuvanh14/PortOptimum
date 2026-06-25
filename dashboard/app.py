"""
dashboard/app.py
----------------
UI layer for the Smart Portfolio Optimizer.
This file contains ONLY Streamlit widgets, layout, metrics, and charts.
All business logic lives in src/services/portfolio_service.py.
"""

import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

import streamlit as st

# --- NEW UI COMPONENTS ---
from dashboard.components.theme import apply_custom_theme
from dashboard.components.sidebar import render_sidebar

from dashboard.components.metrics import (
    render_portfolio_metrics,
    render_risk_metrics,
    render_backtest_metrics,
    render_monte_carlo_metrics,
)
from dashboard.components.charts import (
    create_allocation_chart,
    create_growth_chart,
    create_frontier_chart,
    create_backtest_chart,
    create_monte_carlo_chart,
)
from src.services.portfolio_service import run_portfolio_pipeline

# ---------------------------------------------------------
# PAGE CONFIG & THEME INITIALIZATION
# ---------------------------------------------------------
st.set_page_config(
    page_title="PortOptimum",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject custom FinTech CSS
apply_custom_theme()

# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------
st.title("PortOptimum")
st.markdown("<p style='color: #94A3B8; font-size: 1.1rem; margin-bottom: 2rem;'>Modern Portfolio Theory, Risk Analytics, and Monte Carlo Simulation.</p>", unsafe_allow_html=True)

# ---------------------------------------------------------
# SIDEBAR CONTROL PANEL
# ---------------------------------------------------------
stocks_input, investment, optimize_button = render_sidebar()

# ---------------------------------------------------------
# MAIN EXECUTION & LAYOUT
# ---------------------------------------------------------
if optimize_button:
    tickers = [stock.strip() for stock in stocks_input.split(",")]
    
    with st.spinner("Compiling Analytics..."):
        result = run_portfolio_pipeline(tickers, investment)
    
    # Use a subtle success banner
    st.info("Analysis Complete. Expected metrics are annualized.")

    # =====================================================
    # TOP ROW: KPI CARDS
    # =====================================================
    st.subheader("Portfolio Health")
    # Assuming render_portfolio_metrics outputs columns of st.metric
    render_portfolio_metrics(result)
    
    st.write("---")

    # =====================================================
    # ROW 2: ALLOCATION & RISK (Left vs Right)
    # =====================================================
    col1, col2 = st.columns([1.5, 1], gap="large")
    
    with col1:
        st.subheader("Current Allocation")
        st.plotly_chart(
            create_allocation_chart(result.weights_df),
            use_container_width=True,
            config={'displayModeBar': False} # Clean chart UI
        )
        
    with col2:
        st.subheader("Risk Profile")
        # Assuming render_risk_metrics outputs metrics or a table
        render_risk_metrics(result)
        
        st.subheader("Asset Distribution")
        st.dataframe(
            result.weights_df,
            use_container_width=True,
            hide_index=True
        )

    # =====================================================
    # ROW 3: HISTORICAL PERFORMANCE & FRONTIER
    # =====================================================
    col3, col4 = st.columns(2, gap="large")
    
    with col3:
        st.subheader("Historical Growth")
        st.plotly_chart(
            create_growth_chart(result.portfolio_growth),
            use_container_width=True,
            config={'displayModeBar': False}
        )
        
    with col4:
        st.subheader("Efficient Frontier")
        st.plotly_chart(
            create_frontier_chart(
                result.frontier_risks,
                result.frontier_returns
            ),
            use_container_width=True,
            config={'displayModeBar': False}
        )

    # =====================================================
    # ROW 4: BACKTESTING & SIMULATION
    # =====================================================
    col5, col6 = st.columns(2, gap="large")
    
    with col5:
        st.subheader("Strategy Backtest")
        bt = result.backtest
        # Create backtest chart (Assuming you added this function based on previous logic)
        st.plotly_chart(
            create_backtest_chart(bt), 
            use_container_width=True,
            config={'displayModeBar': False}
        )
        render_backtest_metrics(bt)
        
    with col6:
        st.subheader("Monte Carlo Forecast")
        mc = result.monte_carlo
        st.plotly_chart(
            create_monte_carlo_chart(mc),
            use_container_width=True,
            config={'displayModeBar': False}
        )
        render_monte_carlo_metrics(mc)

    # =====================================================
    # FOOTER: EXPORTS & LOGS
    # =====================================================
    st.write("---")
    st.subheader("Data Export")
    
    csv = result.weights_df.to_csv(index=False)
    st.download_button(
        label="Download Allocation Map (CSV)",
        data=csv,
        file_name="optimal_portfolio_weights.csv",
        mime="text/csv",
        use_container_width=False
    )