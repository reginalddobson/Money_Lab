"""
Money Lab
S&P 500 Company List Updater

Purpose:
    Download the current S&P 500 constituent list
    and save it as data/stocks.csv.
"""

import pandas as pd


# Public S&P 500 constituent CSV
SP500_CSV_URL = (
    "https://raw.githubusercontent.com/"
    "datasets/s-and-p-500-companies/"
    "main/data/constituents.csv"
)


# ==================================================
# LOAD S&P 500 LIST
# ==================================================

sp500_df = pd.read_csv(SP500_CSV_URL)


# ==================================================
# KEEP THE COLUMNS MONEY LAB NEEDS
# ==================================================

stocks_df = sp500_df[
    [
        "Symbol",
        "Security",
        "GICS Sector",
        "GICS Sub-Industry"
    ]
].copy()


# ==================================================
# RENAME COLUMNS
# ==================================================

stocks_df.columns = [
    "Ticker",
    "Company",
    "Sector",
    "Industry"
]


# ==================================================
# YAHOO FINANCE TICKER FORMAT
#
# Example:
# BRK.B -> BRK-B
# ==================================================

stocks_df["Ticker"] = stocks_df["Ticker"].str.replace(
    ".",
    "-",
    regex=False
)


# ==================================================
# SAVE MASTER STOCK UNIVERSE
# ==================================================

stocks_df.to_csv(
    "data/stocks.csv",
    index=False
)


# ==================================================
# CONFIRM RESULTS
# ==================================================

print(
    f"S&P 500 stock universe saved successfully: "
    f"{len(stocks_df)} securities"
)

print()

print(stocks_df.head(10))