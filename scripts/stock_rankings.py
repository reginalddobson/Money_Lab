"""
Money Lab
Stock Rankings Engine

Purpose:
    Pull stock data from Yahoo Finance,
    calculate repaired multi-timeframe returns,
    collect investment and 5C metrics,
    rank S&P 500 stocks by 1-year return,
    and save results to CSV.
"""

import yfinance as yf
import pandas as pd
from datetime import datetime


# ==================================================
# FORMATTING FUNCTIONS
# ==================================================

def format_market_cap(value):
    if value is None:
        return None

    if value >= 1_000_000_000_000:
        return f"${value / 1_000_000_000_000:.2f}T"

    if value >= 1_000_000_000:
        return f"${value / 1_000_000_000:.2f}B"

    if value >= 1_000_000:
        return f"${value / 1_000_000:.2f}M"

    return f"${value:,.0f}"


def format_dividend_yield(value):
    if value is None:
        return None

    return f"{value:.2f}%"


def format_volume(value):
    if value is None:
        return None

    if value >= 1_000_000_000:
        return f"{value / 1_000_000_000:.2f}B"

    if value >= 1_000_000:
        return f"{value / 1_000_000:.2f}M"

    if value >= 1_000:
        return f"{value / 1_000:.2f}K"

    return f"{value:,}"


def format_percentage(value):
    """
    Convert decimal financial ratios into readable percentages.

    Example:
        0.12 becomes 12.00%
    """

    if value is None:
        return None

    return f"{value * 100:.2f}%"


# ==================================================
# RETURN CALCULATION
# ==================================================

def calculate_return(history, trading_days):
    """
    Calculate percentage return using repaired,
    adjusted closing prices.

    Approximate trading-day periods:
        21  = 1 month
        63  = 3 months
        126 = 6 months
        252 = 1 year
    """

    if history.empty or len(history) <= trading_days:
        return None

    latest_close = history["Close"].iloc[-1]

    earlier_close = history["Close"].iloc[
        -(trading_days + 1)
    ]

    if pd.isna(latest_close) or pd.isna(earlier_close):
        return None

    if earlier_close == 0:
        return None

    return round(
        (
            (latest_close - earlier_close)
            / earlier_close
        ) * 100,
        2
    )


# ==================================================
# STOCK UNIVERSE
# ==================================================

stocks_master = pd.read_csv(
    "data/stocks.csv"
)

stocks = (
    stocks_master["Ticker"]
    .dropna()
    .unique()
    .tolist()
)

total_stocks = len(stocks)

print(
    f"Money Lab will analyze "
    f"{total_stocks} S&P 500 securities."
)

print()


# ==================================================
# COLLECT STOCK DATA
# ==================================================

rows = []

failed_tickers = []

for index, ticker in enumerate(
    stocks,
    start=1
):

    print(
        f"[{index}/{total_stocks}] "
        f"Processing {ticker}..."
    )

    try:

        company = yf.Ticker(ticker)

        # ------------------------------------------
        # General company / financial information
        # ------------------------------------------

        info = company.info

        # ------------------------------------------
        # Historical Price Data
        #
        # auto_adjust=True:
        # Adjusts historical OHLC prices for
        # stock splits and other corporate actions.
        #
        # repair=True:
        # Attempts to repair Yahoo Finance price
        # anomalies including 100x errors and
        # incorrect adjustments.
        # ------------------------------------------

        history = company.history(
            period="5y",
            interval="1d",
            auto_adjust=True,
            repair=True
        )

        # Remove rows without a valid Close value
        history = history.dropna(
            subset=["Close"]
        )

        if history.empty:

            print(
                f"SKIPPED {ticker}: "
                f"No valid historical data."
            )

            failed_tickers.append(ticker)

            continue

        latest_close = float(
            history["Close"].iloc[-1]
        )

        # ------------------------------------------
        # Calculate performance
        # ------------------------------------------

        one_month_return = calculate_return(
            history,
            21
        )

        three_month_return = calculate_return(
            history,
            63
        )

        six_month_return = calculate_return(
            history,
            126
        )

        one_year_return = calculate_return(
            history,
            252
        )

        # A stock without enough 1-year history
        # should not participate in the main ranking.
        if one_year_return is None:

            print(
                f"SKIPPED {ticker}: "
                f"Not enough valid 1-year history."
            )

            failed_tickers.append(ticker)

            continue

        # ------------------------------------------
        # Backup metadata from stocks.csv
        # ------------------------------------------

        master_row = stocks_master[
            stocks_master["Ticker"] == ticker
        ]

        if not master_row.empty:

            master_company = (
                master_row.iloc[0]["Company"]
            )

            master_sector = (
                master_row.iloc[0]["Sector"]
            )

            master_industry = (
                master_row.iloc[0]["Industry"]
            )

        else:

            master_company = None
            master_sector = None
            master_industry = None

        # ------------------------------------------
        # Build one stock record
        # ------------------------------------------

        rows.append({

            # ======================================
            # BASIC COMPANY INFORMATION
            # ======================================

            "Date": datetime.today().strftime(
                "%Y-%m-%d"
            ),

            "Ticker": ticker,

            "Company": (
                master_company
                or info.get("longName")
            ),

            "Sector": (
                 master_sector
                or info.get("sector")
            ),

            "Industry": (
                master_industry
                or info.get("industry")
            ),

            "Business Summary": info.get(
                "longBusinessSummary"
            ),

            # ======================================
            # MARKET DATA
            # ======================================

            "Latest Close": round(
                latest_close,
                2
            ),

            "52 Week High": info.get(
                "fiftyTwoWeekHigh"
            ),

            "52 Week Low": info.get(
                "fiftyTwoWeekLow"
            ),

            "Average Volume": format_volume(
                info.get("averageVolume")
            ),

            # ======================================
            # PERFORMANCE
            # ======================================

            "1M Return %": one_month_return,

            "3M Return %": three_month_return,

            "6M Return %": six_month_return,

            "1Y Return %": one_year_return,

            # ======================================
            # COMPANY / VALUATION
            # ======================================

            "Market Cap": format_market_cap(
                info.get("marketCap")
            ),

            "P/E Ratio": (
                round(
                    info.get("trailingPE"),
                    2
                )
                if info.get("trailingPE")
                is not None
                else None
            ),

            "Dividend Yield": (
                format_dividend_yield(
                    info.get("dividendYield")
                )
            ),

            # ======================================
            # 5C — CUSTOMERS
            # ======================================

            "Revenue Growth": (
                format_percentage(
                    info.get("revenueGrowth")
                )
            ),

            "Earnings Growth": (
                format_percentage(
                    info.get("earningsGrowth")
                )
            ),

            "Profit Margin": (
                format_percentage(
                    info.get("profitMargins")
                )
            ),

            "Operating Margin": (
                format_percentage(
                    info.get("operatingMargins")
                )
            ),

            # ======================================
            # 5C — COLLABORATORS
            # ======================================

            "Institutional Ownership": (
                format_percentage(
                    info.get(
                        "heldPercentInstitutions"
                    )
                )
            ),

            "Insider Ownership": (
                format_percentage(
                    info.get(
                        "heldPercentInsiders"
                    )
                )
            )
        })

    except Exception as error:

        failed_tickers.append(ticker)

        print(
            f"FAILED {ticker}: {error}"
        )

        continue


# ==================================================
# CREATE DATAFRAME
# ==================================================

df = pd.DataFrame(rows)

if df.empty:

    raise RuntimeError(
        "No stock data was collected. "
        "stock_rankings.csv was not updated."
    )


# ==================================================
# DATA QUALITY CHECKS
# ==================================================

# Money Lab preserves source-derived values.
#
# These checks DO NOT:
#   - delete unusual values
#   - cap values
#   - replace values
#   - estimate missing values
#
# They only identify observations that deserve
# additional review.


# --------------------------------------------------
# EXTREME 1-YEAR RETURN
# --------------------------------------------------

df["Return Review"] = df[
    "1Y Return %"
].apply(
    lambda value:
    "REVIEW"
    if pd.notna(value)
    and abs(value) > 500
    else ""
)


# --------------------------------------------------
# INSTITUTIONAL OWNERSHIP REVIEW
# --------------------------------------------------

def parse_percentage(value):
    """
    Convert formatted percentage text back into
    a numeric percentage for quality checks.

    Example:
        "87.44%" -> 87.44
    """

    if pd.isna(value):
        return None

    try:
        return float(
            str(value).replace("%", "")
        )

    except (ValueError, TypeError):
        return None


df["Institutional Ownership Review"] = df[
    "Institutional Ownership"
].apply(
    lambda value:
    "REVIEW"
    if (
        parse_percentage(value) is not None
        and parse_percentage(value) > 100
    )
    else ""
)


# --------------------------------------------------
# CONSOLIDATED DATA QUALITY STATUS
# --------------------------------------------------

def create_data_quality_status(row):
    """
    Create the primary Money Lab data-quality status.

    For v1.0, extreme 1-year returns trigger
    a formal REVIEW status.

    Institutional ownership above 100% is handled
    separately as a field-level caution because it
    occurs too frequently in the source data to treat
    every occurrence as a company-level data failure.
    """

    if row["Return Review"] == "REVIEW":
        return "REVIEW: Extreme 1Y Return"

    return "OK"


df["Data Quality"] = df.apply(
    create_data_quality_status,
    axis=1
)


# ==================================================
# CREATE RANKINGS
# ==================================================

# Current ranking methodology:
#
# Rank #1 = highest 1-year percentage return.
#
# Money Lab does NOT currently use a weighted
# composite score for rankings.

df = df.sort_values(
    by="1Y Return %",
    ascending=False,
    na_position="last"
).reset_index(drop=True)

df.insert(
    0,
    "Rank",
    range(
        1,
        len(df) + 1
    )
)


# ==================================================
# SAVE DATA
# ==================================================

df.to_csv(
    "data/stock_rankings.csv",
    index=False
)


# ==================================================
# SUMMARY
# ==================================================

print()
print("=" * 65)

print(
    f"Successfully processed: "
    f"{len(df)}"
)

print(
    f"Failed/skipped: "
    f"{len(failed_tickers)}"
)

print(
    "Saved: data/stock_rankings.csv"
)

return_review_count = (
    df["Return Review"] == "REVIEW"
).sum()

ownership_caution_count = (
    df["Institutional Ownership Review"]
    == "REVIEW"
).sum()

data_quality_review_count = (
    df["Data Quality"] != "OK"
).sum()

print(
    f"Extreme returns requiring review: "
    f"{return_review_count}"
)

print(
    f"Ownership values requiring caution: "
    f"{ownership_caution_count}"
)

print(
    f"Companies with Data Quality REVIEW: "
    f"{data_quality_review_count}"
)

if failed_tickers:

    print()
    print(
        "Failed/skipped tickers:"
    )

    print(
        ", ".join(
            failed_tickers
        )
    )

print("=" * 65)

print()

# Display top 25 rankings for validation

print(df[[
    "Rank",
    "Ticker",
    "Company",
    "Sector",
    "Industry",
    "Latest Close",
    "1Y Return %",
    "Data Quality"
]].head(25))