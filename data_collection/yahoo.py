"""
===========================================================
Money Lab
Yahoo Finance Data Collection Module

Purpose:
    Provide reusable functions for downloading
    stock and ETF data from Yahoo Finance.

This module should ONLY be responsible for
collecting market data.

It should NOT:
    - rank stocks
    - calculate scores
    - create charts
    - interact with Streamlit

Single Responsibility:
    Download data.
===========================================================
"""

import yfinance as yf


def get_asset(ticker):
    """
    Returns a Yahoo Finance asset object.

    Parameters
    ----------
    ticker : str
        Stock or ETF ticker symbol.

    Returns
    -------
    yf.Ticker
        Yahoo Finance object.
    """

    return yf.Ticker(ticker)


def get_history(ticker, period="1y"):
    """
    Download historical price data.

    Parameters
    ----------
    ticker : str
        Stock or ETF ticker.

    period : str
        Time period requested.

    Returns
    -------
    pandas.DataFrame
        Historical market prices.
    """

    asset = get_asset(ticker)

    return asset.history(period=period)


def get_info(ticker):
    """
    Download company or ETF information.

    Returns
    -------
    dict
    """

    asset = get_asset(ticker)

    return asset.info