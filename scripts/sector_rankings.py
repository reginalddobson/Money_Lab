"""
Money Lab
Sector Rankings Engine

Purpose:
    Read stock rankings,
    group stocks by sector,
    calculate average sector return,
    rank sectors,
    and save results to CSV.
"""

import pandas as pd

# Load stock rankings created by stock_rankings.py
stock_df = pd.read_csv("data/stock_rankings.csv")

# Group stocks by sector and calculate sector-level metrics
sector_df = (
    stock_df
    .groupby("Sector")
    .agg(
        Stock_Count=("Ticker", "count"),
        Average_1Y_Return=("1Y Return %", "mean"),
        Best_Stock=("Ticker", "first")
    )
    .reset_index()
)

# Round average return
sector_df["Average_1Y_Return"] = sector_df["Average_1Y_Return"].round(2)

# Rank sectors by average 1-year return
sector_df = sector_df.sort_values(
    by="Average_1Y_Return",
    ascending=False
).reset_index(drop=True)

sector_df.insert(0, "Rank", range(1, len(sector_df) + 1))

# Save results
sector_df.to_csv("data/sector_rankings.csv", index=False)

# Print results
print(sector_df)