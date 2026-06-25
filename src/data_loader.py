import yfinance as yf
import pandas as pd
import os
import requests
from io import StringIO


# ==========================================================
# PRICE DATA
# ==========================================================

def download_stock_data(tickers, start_date, end_date):
    """
    Download historical stock prices from Yahoo Finance.
    """

    data = yf.download(
        tickers,
        start=start_date,
        end=end_date,
        auto_adjust=True,
        progress=False,
    )

    return data


def save_data(data, filename):
    """
    Save downloaded dataframe.
    """

    os.makedirs("data/raw", exist_ok=True)

    filepath = os.path.join("data", "raw", filename)

    data.to_csv(filepath)

    print(f"Saved to {filepath}")


# ==========================================================
# STOCK DATABASE
# ==========================================================

def create_stock_database():
    """
    Creates a master stock database.

    Output:
        data/raw/stocks.csv
    """

    print("Building stock database...")

    # -----------------------------
    # S&P 500
    # -----------------------------
    url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/137.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    sp500 = pd.read_html(
        StringIO(response.text)
    )[0]

    sp500 = sp500.rename(
        columns={
            "Symbol": "Ticker",
            "Security": "Company",
            "GICS Sector": "Sector",
            "GICS Sub-Industry": "Industry",
        }
    )

    sp500["Exchange"] = "NYSE/NASDAQ"
    sp500["Country"] = "USA"

    sp500 = sp500[
        [
            "Ticker",
            "Company",
            "Sector",
            "Industry",
            "Exchange",
            "Country",
        ]
    ]

    # -----------------------------
    # NIFTY 50
    # -----------------------------
    nifty = pd.DataFrame(
        [
            ["RELIANCE.NS","Reliance Industries","Energy","Oil & Gas","NSE","India"],
            ["TCS.NS","Tata Consultancy Services","Technology","IT Services","NSE","India"],
            ["INFY.NS","Infosys","Technology","IT Services","NSE","India"],
            ["HDFCBANK.NS","HDFC Bank","Financial","Banking","NSE","India"],
            ["ICICIBANK.NS","ICICI Bank","Financial","Banking","NSE","India"],
            ["LT.NS","Larsen & Toubro","Industrials","Construction","NSE","India"],
            ["SBIN.NS","State Bank of India","Financial","Banking","NSE","India"],
            ["BHARTIARTL.NS","Bharti Airtel","Telecom","Telecom","NSE","India"],
            ["ITC.NS","ITC","Consumer","Consumer Goods","NSE","India"],
            ["HINDUNILVR.NS","Hindustan Unilever","Consumer","FMCG","NSE","India"],
            ["AXISBANK.NS","Axis Bank","Financial","Banking","NSE","India"],
            ["KOTAKBANK.NS","Kotak Mahindra Bank","Financial","Banking","NSE","India"],
            ["ASIANPAINT.NS","Asian Paints","Materials","Paints","NSE","India"],
            ["MARUTI.NS","Maruti Suzuki","Automobile","Automobile","NSE","India"],
            ["SUNPHARMA.NS","Sun Pharma","Healthcare","Pharmaceuticals","NSE","India"],
            ["ULTRACEMCO.NS","UltraTech Cement","Materials","Cement","NSE","India"],
            ["BAJFINANCE.NS","Bajaj Finance","Financial","NBFC","NSE","India"],
            ["NTPC.NS","NTPC","Utilities","Power","NSE","India"],
            ["POWERGRID.NS","Power Grid","Utilities","Power","NSE","India"],
            ["TITAN.NS","Titan","Consumer","Luxury Goods","NSE","India"],
        ],
        columns=[
            "Ticker",
            "Company",
            "Sector",
            "Industry",
            "Exchange",
            "Country",
        ],
    )

    # -----------------------------
    # Merge
    # -----------------------------
    stocks = pd.concat(
        [
            sp500,
            nifty,
        ],
        ignore_index=True,
    )

    stocks = stocks.drop_duplicates(
        subset="Ticker"
    )

    stocks = stocks.sort_values(
        "Ticker"
    ).reset_index(drop=True)

    os.makedirs("data", exist_ok=True)

    stocks.to_csv(
        "data/raw/stocks.csv",
        index=False,
    )

    print(f"Created database with {len(stocks)} stocks.")

    return stocks

def get_available_stocks():
    """
    Load the master stock database.
    """

    stocks = pd.read_csv("data/raw/stocks.csv")

    stocks = stocks.sort_values(
        by=["Company"]
    ).reset_index(drop=True)

    return stocks

# ==========================================================
# LOAD STOCK DATABASE
# ==========================================================

def load_stock_database():
    """
    Loads stocks.csv
    """

    return pd.read_csv("data/raw/stocks.csv")