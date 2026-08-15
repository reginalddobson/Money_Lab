# Money Lab Database Schema

## Purpose

The database stores both the latest market snapshot and historical data over time.

Money Lab uses the database so the platform can track trends, compare past rankings, and generate insights.

---

# Core Tables

## 1. assets

Stores basic information about every investment tracked.

Examples:
- VOO
- QQQ
- AAPL
- MSFT

| Column | Description |
|---|---|
| asset_id | Unique ID |
| ticker | Stock or ETF symbol |
| name | Company or ETF name |
| asset_type | stock or etf |
| sector | Sector, if applicable |
| category | ETF category, if applicable |

---

## 2. daily_prices

Stores historical price data.

| Column | Description |
|---|---|
| price_id | Unique ID |
| ticker | Stock or ETF symbol |
| date | Trading date |
| open | Opening price |
| high | Highest price |
| low | Lowest price |
| close | Closing price |
| volume | Trading volume |

---

## 3. fundamentals

Stores company financial metrics.

| Column | Description |
|---|---|
| fundamental_id | Unique ID |
| ticker | Stock symbol |
| date_collected | Date data was collected |
| market_cap | Company value |
| pe_ratio | Price-to-earnings ratio |
| profit_margin | Profit margin |
| return_on_equity | ROE |
| debt_to_equity | Debt-to-equity ratio |

---

## 4. rankings

Stores Money Lab rankings over time.

| Column | Description |
|---|---|
| ranking_id | Unique ID |
| ticker | Stock or ETF symbol |
| date | Ranking date |
| rank | Rank number |
| score | Money Lab Score |
| category | etf, stock, or sector |

---

# Design Principle

The database separates raw data from analytics.

Raw data:
- prices
- company information
- fundamentals

Analytics:
- rankings
- scores
- insights

This makes Money Lab easier to expand later.