"""
Application-wide configuration.

All configurable values should live here.
Avoid hardcoding values anywhere else in the project.
"""

# ---------------------------------------------------
# Historical Data
# ---------------------------------------------------

DEFAULT_START_DATE = "2020-01-01"

DEFAULT_END_DATE = "2025-01-01"

# ---------------------------------------------------
# Benchmark
# ---------------------------------------------------

DEFAULT_BENCHMARK = "^GSPC"

# Other examples:
# "^NSEI"  -> NIFTY 50
# "^DJI"   -> Dow Jones
# "^IXIC"  -> Nasdaq

# ---------------------------------------------------
# Portfolio
# ---------------------------------------------------

DEFAULT_INVESTMENT = 100000

DEFAULT_TICKERS = [
    "AAPL",
    "MSFT",
    "GOOG",
    "TSLA"
]

# ---------------------------------------------------
# Monte Carlo
# ---------------------------------------------------

MONTE_CARLO_SIMULATIONS = 1000

MONTE_CARLO_DAYS = 252

# ---------------------------------------------------
# Risk
# ---------------------------------------------------

RISK_FREE_RATE = 0.02

VAR_CONFIDENCE = 0.95