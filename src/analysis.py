import pandas as pd


def calculate_mean_returns(returns):

    return returns.mean()


def calculate_volatility(returns):

    return returns.std()


def calculate_correlation_matrix(returns):

    return returns.corr()