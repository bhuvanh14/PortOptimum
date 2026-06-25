from src.preprocessing import (
    load_data,
    get_close_prices,
    calculate_daily_returns
)

from src.analysis import (
    calculate_mean_returns,
    calculate_volatility,
    calculate_correlation_matrix
)

from src.visualization import plot_correlation_heatmap
from src.optimizer import optimize_portfolio
from src.optimizer import (
    optimize_portfolio,
    save_weights
)

from src.visualization import (
    plot_correlation_heatmap,
    plot_portfolio_weights
)



def main():

    data = load_data("data/raw/stocks.csv")

    close_prices = get_close_prices(data)

    returns = calculate_daily_returns(close_prices)

    mean_returns = calculate_mean_returns(returns)

    volatility = calculate_volatility(returns)

    correlation = calculate_correlation_matrix(returns)

    weights, performance = optimize_portfolio(close_prices)

    print("\nOptimal Portfolio Allocation:\n")

    for stock, weight in weights.items():
        print(f"{stock}: {weight*100:.2f}%")

    print("\nAverage Daily Returns:\n")
    print(mean_returns)

    print("\nVolatility:\n")
    print(volatility)

    print("\nCorrelation Matrix:\n")
    print(correlation)
    
    best_stock = mean_returns.idxmax()
    worst_stock = mean_returns.idxmin()

    print(f"Best Stock: {best_stock}")
    print(f"Worst Stock: {worst_stock}")

    plot_correlation_heatmap(correlation)
    expected_return, volatility, sharpe = performance

    print("\nPortfolio Performance")

    print(f"Expected Annual Return : {expected_return:.2%}")
    print(f"Annual Volatility      : {volatility:.2%}")
    print(f"Sharpe Ratio           : {sharpe:.2f}")

    save_weights(weights)
    plot_portfolio_weights(weights)

if __name__ == "__main__":
    main()


"""
from src.data_loader import download_stock_data, save_data


def main():

    tickers = [
        "AAPL",
        "MSFT",
        "GOOG",
        "TSLA"
    ]

    data = download_stock_data(
        tickers=tickers,
        start_date="2020-01-01",
        end_date="2025-01-01"
    )

    print(data.head())

    save_data(data, "stocks.csv")


if __name__ == "__main__":
    main()
"""
