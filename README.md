# Money Lab

### ECG Investment Intelligence Platform

Money Lab is a Python-based investment research application designed to organize financial market data into a structured, easy-to-understand framework.

The platform focuses on **decision support rather than prediction**. Instead of attempting to tell users which investment will increase in value, Money Lab collects market and company data, organizes it into rankings and research categories, and helps users understand why an investment may deserve further research.

Money Lab v1.0 focuses primarily on companies within the **S&P 500** and introduces the **ECG 5C Investment Framework**.

---

## Project Purpose

Financial platforms often provide large amounts of market data without clearly explaining how the information relates to an investment decision.

Money Lab was created to answer a more useful question:

> **Why should I research this investment?**

The project combines financial data, rankings, company profiles, sector analysis, and a structured 5C framework to make investment research easier to navigate and explain.

---

## Version 1.0 Features

Money Lab v1.0 includes:

* S&P 500 stock universe
* Stock rankings
* ETF rankings
* Sector rankings
* Multi-timeframe stock returns
* Company search
* Sector filtering
* Company profiles
* Valuation metrics
* Business summaries
* Industry peer comparisons
* Sector comparisons
* Ownership metrics
* Market context
* Data-quality review flags
* ECG 5C Investment Framework

---

# ECG 5C Investment Framework

The 5C framework is the core analytical structure of Money Lab.

It organizes company research into five categories:

## 1. Company

Answers:

> **What company am I researching and what does its financial profile look like?**

Current metrics include:

* Company name
* Sector
* Industry
* Business summary
* Latest closing price
* Market capitalization
* P/E ratio
* Dividend yield

---

## 2. Customers

Answers:

> **What do the company's growth and operating results suggest about business demand and performance?**

Current indicators include:

* Revenue Growth
* Earnings Growth
* Profit Margin
* Operating Margin

These metrics are used as indicators of business performance. They do not represent direct customer-count data.

---

## 3. Competitors

Answers:

> **How is the company performing relative to similar S&P 500 companies?**

Money Lab separates competitor analysis into two levels.

### Industry Comparison

The company is compared with other available S&P 500 companies in the same GICS sub-industry.

Metrics include:

* Industry performance rank
* Company 1-year return
* Industry peer average return
* Return versus industry peer average
* Best-performing industry peer
* Company P/E
* Industry peer average P/E
* Industry peer table

### Broader Sector Position

The company is also compared against other available companies within its broader GICS sector.

Metrics include:

* Sector rank
* Sector average return
* Return versus sector average
* Best-performing sector peer

This allows Money Lab to distinguish between **closer operating peers** and the company's **broader market position**.

---

## 4. Collaborators

Answers:

> **What ownership and market-participation factors surround the company?**

Current indicators include:

* Institutional Ownership
* Insider Ownership
* Average Daily Trading Volume

Money Lab also identifies institutional-ownership values that require additional caution when interpreting source-reported data.

Future versions may expand this section to include:

* Major institutional holders
* ETF exposure
* Suppliers
* Strategic partners
* Analyst coverage

---

## 5. Context

Answers:

> **What broader market conditions surround the company?**

Current indicators include:

* Company 1-year return
* S&P 500 sector average 1-year return
* Company return versus sector
* Best-performing S&P 500 sector
* Best-performing tracked ETF
* Latest closing price
* 52-week high
* 52-week low
* Position within the 52-week trading range

Future versions may incorporate macroeconomic information such as inflation, interest rates, economic indicators, and market breadth.

---

# Ranking Methodology

Money Lab v1.0 uses a transparent ranking methodology.

Stocks are currently ranked by:

> **Trailing 1-Year Return %**

The company with the highest 1-year return receives Rank #1.

### Important

A high Money Lab rank does **not** mean that Money Lab recommends purchasing the stock.

The current ranking represents **historical price performance**, not overall investment quality.

For example:

```text
Rank #1
=
Highest calculated 1-year return
```

It does **not** mean:

```text
Rank #1
=
Best investment
```

Future versions may introduce a separate multi-factor Money Lab Score.

---

# Return Calculations

Money Lab calculates several performance periods:

* 1 Month — approximately 21 trading days
* 3 Months — approximately 63 trading days
* 6 Months — approximately 126 trading days
* 1 Year — approximately 252 trading days

The general return formula is:

```text
Return % =
((Latest Price - Earlier Price) / Earlier Price) × 100
```

Historical prices are retrieved through `yfinance`.

The rankings engine requests adjusted historical prices and uses repair functionality to help account for corporate actions and potential price-data anomalies.

---

# Latest Close

**Latest Close** represents the most recent completed closing price available when the Money Lab data-generation script was run.

It is not necessarily the price an investor could purchase the security for at the current moment.

Money Lab v1.0 is not intended to provide real-time quotes.

---

# Data Quality

Scaling Money Lab from a small development dataset to the S&P 500 exposed several important real-world data-quality issues.

Instead of silently modifying unusual values, Money Lab follows the principle:

> **Preserve the source-derived value and flag unusual observations for review.**

Current controls include:

### Extreme Return Review

Extremely large trailing 1-year returns are flagged:

```text
REVIEW: Extreme 1Y Return
```

The flag does not automatically mean the value is incorrect.

It indicates that the observation should receive additional verification before interpretation.

### Institutional Ownership Caution

Source-reported institutional ownership values above 100% are preserved but marked for caution.

Money Lab does not artificially cap these values at 100%.

### Missing Data

If a reliable value is unavailable, Money Lab displays:

```text
N/A
```

The application does not invent or estimate missing financial data.

---

# Data Sources

### S&P 500 Company Universe

A master stock list provides:

* Ticker
* Company
* GICS Sector
* GICS Sub-Industry

### Yahoo Finance / yfinance

Money Lab currently uses `yfinance` for financial and market information including:

* Historical prices
* Company summaries
* Market capitalization
* P/E ratios
* Dividend information
* Revenue growth
* Earnings growth
* Profit margins
* Operating margins
* Trading volume
* Institutional ownership
* Insider ownership

---

# Technology Stack

Money Lab v1.0 uses:

* Python
* Streamlit
* Pandas
* yfinance
* SciPy
* lxml
* Git
* GitHub

---

# Project Structure

```text
Money_Lab/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── stocks.csv
│   ├── stock_rankings.csv
│   ├── etf_rankings.csv
│   └── sector_rankings.csv
│
├── scripts/
│   ├── stock_rankings.py
│   ├── sector_rankings.py
│   └── update_sp500_list.py
│
├── data_collection/
│
├── docs/
│   ├── Architecture.md
│   ├── Database_Schema.md
│   └── Money_Lab_Developer_Guide.md
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

# Running Money Lab Locally

## 1. Clone the repository

```bash
git clone <repository-url>
```

## 2. Enter the project directory

```bash
cd Money_Lab
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Launch the Streamlit application

```bash
python -m streamlit run dashboard/app.py
```

Streamlit will provide a local URL that can be opened in a web browser.

---

# Updating Market Data

To refresh the S&P 500 company universe:

```bash
python scripts/update_sp500_list.py
```

To rebuild stock rankings:

```bash
python scripts/stock_rankings.py
```

To rebuild sector rankings:

```bash
python scripts/sector_rankings.py
```

---

# Live Demo

A public Streamlit deployment will be added here.

```text
Live Demo: Coming Soon
```

---

# Version 1.0 Scope

Version 1.0 establishes the core Money Lab research framework.

The goal of this release is not to include every possible investment-analysis feature.

Instead, v1.0 demonstrates:

* Financial-data collection
* Data processing
* Ranking methodology
* S&P 500 classification
* Interactive dashboards
* Financial metric interpretation
* Peer analysis
* Data-quality controls
* Structured investment research through the ECG 5C framework

Future development can build on this foundation without redesigning the core application.

---

# Future Development

Potential future enhancements include:

* Watchlists
* Portfolio tracking
* Historical ranking analysis
* Advanced stock screening
* Dividend analysis
* Economic indicators
* Options analysis
* Market breadth
* Earnings tracking
* News and event integration
* Additional ETF analysis
* Multi-factor investment scoring
* AI-assisted research

These features are outside the scope of Money Lab v1.0.

---

# Disclaimer

Money Lab is an educational and decision-support project.

It is **not financial advice**, does not provide investment recommendations, and does not attempt to predict future stock prices.

Market and financial information may be delayed, incomplete, inaccurate, or unavailable. Users should independently verify information before making financial decisions.

---

## Money Lab v1.0

**Decision Support Over Prediction.**
**Transparency Over Complexity.**
**Data First.**
