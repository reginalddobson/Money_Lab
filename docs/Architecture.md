# Money Lab Architecture

## Mission

Money Lab is an investment intelligence platform designed to transform raw financial market data into meaningful insights through data collection, analytics, scoring models, and visualization.

The goal is not to recommend investments, but to help investors better understand the market using objective, data-driven analysis.

---

# Core Architecture

                Yahoo Finance
                       │
                       ▼
              Market Data Engine
                       │
                       ▼
              Data Validation Layer
                       │
                       ▼
                  SQLite Database
                       │
                       ▼
               Analytics Engine
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
   ETF Rankings   Sector Rankings  Stock Rankings
        │              │              │
        └──────────────┼──────────────┘
                       ▼
                 Insight Engine
                       │
                       ▼
              Streamlit Dashboard

---

# Major Components

## Market Data Engine

Responsible for collecting data from external APIs.

Examples:

- ETFs
- Stocks
- Historical Prices
- Fundamentals

---

## Database

Stores both historical and current market information.

Eventually this database will contain:

- Daily Prices
- Company Information
- ETF Information
- Historical Rankings
- Score History

---

## Analytics Engine

Transforms raw data into useful information.

Examples:

- Returns
- Relative Strength
- Sector Performance
- ETF Performance

---

## Ranking Engine

Ranks:

- Stocks
- ETFs
- Sectors

using proprietary Money Lab scoring algorithms.

---

## Insight Engine

Generates observations from the data.

Example:

"Technology has been the strongest sector for six consecutive weeks."

---

## Dashboard

Displays:

- Market Overview
- ETF Rankings
- Sector Rankings
- Stock Rankings
- Portfolio Analysis

---

# Development Philosophy

Every feature added to Money Lab must answer one question:

"What decision does this help an investor make?"

If a feature does not improve decision-making, it does not belong in Money Lab.