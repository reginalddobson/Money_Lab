import yfinance as yf
import pandas as pd

tickers = ["VOO", "VTI", "QQQ", "SCHD"]

rows = []

for ticker in tickers:
    fund = yf.Ticker(ticker)
    info = fund.info
    history = fund.history(period="1y")

    latest_close = history["Close"].iloc[-1]
    first_close = history["Close"].iloc[0]

    one_year_return = ((latest_close - first_close) / first_close) * 100

    rows.append({
        "Ticker": ticker,
        "Name": info.get("longName"),
        "Latest Close": round(latest_close, 2),
        "1Y Return %": round(one_year_return, 2)
    })

df = pd.DataFrame(rows)

df = df.sort_values(
    by="1Y Return %",
    ascending=False
)

df["Rank"] = range(1, len(df) + 1)

df.to_csv("data/etf_rankings.csv", index=False)

print(df[[
    "Rank",
    "Ticker",
    "Name",
    "1Y Return %"
]])