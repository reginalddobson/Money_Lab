import streamlit as st
import pandas as pd

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Money Lab",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# LOAD DATA
# ==================================================

etf_df = pd.read_csv("data/etf_rankings.csv")
stock_df = pd.read_csv("data/stock_rankings.csv")
sector_df = pd.read_csv("data/sector_rankings.csv")

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("Money Lab")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📈 Stocks",
        "📊 ETFs",
        "🏭 Sectors",
        "⭐ 5C Analysis"
    ]
)

# ==================================================
# HOME PAGE
# ==================================================

if page == "🏠 Home":

    st.title("📈 Money Lab")
    st.caption("Investment Intelligence Platform")

    # -----------------------------------------
    # Market Snapshot
    # -----------------------------------------

    st.subheader("Market Snapshot")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "ETFs",
        len(etf_df),
        help="Number of ETFs currently tracked."
    )

    col2.metric(
        "Stocks",
        len(stock_df),
        help="Number of companies currently tracked."
    )

    col3.metric(
        "Sectors",
        len(sector_df),
        help="Number of sectors represented."
    )

    col4.metric(
        "Last Updated",
        stock_df["Date"].iloc[0],
        help="Last time rankings were generated."
    )

    st.divider()

    # -----------------------------------------
    # Market Leaders
    # -----------------------------------------

    st.subheader("🏆 Market Leaders")

    leader1, leader2, leader3 = st.columns(3)

    leader1.metric(
        "Best ETF",
        etf_df.iloc[0]["Ticker"],
        f"{etf_df.iloc[0]['1Y Return %']}%"
    )

    leader2.metric(
        "Best Stock",
        stock_df.iloc[0]["Ticker"],
        f"{stock_df.iloc[0]['1Y Return %']}%"
    )

    leader3.metric(
        "Best Sector",
        sector_df.iloc[0]["Sector"],
        f"{sector_df.iloc[0]['Average_1Y_Return']}%"
    )

    st.divider()

    # -----------------------------------------
    # Metric Definitions
    # -----------------------------------------

    with st.expander("Metric Definitions"):

        st.write("""
**Latest Close**  
The most recent closing stock price.

**1M Return %**  
Performance over approximately one month.

**3M Return %**  
Performance over approximately three months.

**6M Return %**  
Performance over approximately six months.

**1Y Return %**  
Performance over approximately one year.

**Market Cap**  
Total market value of all company shares.

**P/E Ratio**  
Price compared to earnings.

**Dividend Yield**  
Annual dividend as a percentage of stock price.

**52 Week High**  
Highest stock price over the past year.

**52 Week Low**  
Lowest stock price over the past year.

**Average Volume**  
Average number of shares traded each day.
""")

    st.divider()

    # -----------------------------------------
    # Charts
    # -----------------------------------------

    st.subheader("Performance Charts")

    left_chart, right_chart = st.columns(2)

    with left_chart:

        st.write("### ETF Performance")

        st.bar_chart(
            etf_df.sort_values(
                "1Y Return %",
                ascending=True
            ),
            x="Ticker",
            y="1Y Return %",
            horizontal=True
        )

    with right_chart:

        st.write("### Sector Performance")

        st.bar_chart(
            sector_df.sort_values(
                "Average_1Y_Return",
                ascending=True
            ),
            x="Sector",
            y="Average_1Y_Return",
            horizontal=True
        )

    st.write("### Stock Performance")

    st.bar_chart(
        stock_df.sort_values(
            "1Y Return %",
            ascending=True
        ),
        x="Ticker",
        y="1Y Return %",
        horizontal=True
    )

    st.divider()

    # -----------------------------------------
    # Tables
    # -----------------------------------------

    st.subheader("ETF Performance")

    st.dataframe(
        etf_df,
        hide_index=True,
        width="stretch"
    )

    st.subheader("Stock Performance")

    home_stock = stock_df.copy()

    if "Date" in home_stock.columns:
        home_stock = home_stock.drop(columns=["Date"])

    st.dataframe(
        home_stock,
        hide_index=True,
        width="stretch"
    )

    st.subheader("Sector Performance")

    st.dataframe(
        sector_df,
        hide_index=True,
        width="stretch"
    )

# ==================================================
# STOCKS PAGE
# ==================================================

elif page == "📈 Stocks":

    st.title("📈 Stock Research")
    st.caption(
        "Search, compare, and research individual companies."
    )

    # -----------------------------------------
    # Filters
    # -----------------------------------------

    filter1, filter2 = st.columns(2)

    sector_options = [
        "All"
    ] + sorted(
        stock_df["Sector"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_sector = filter1.selectbox(
        "Filter by Sector",
        sector_options
    )

    search_text = filter2.text_input(
        "Search by Ticker or Company"
    )

    stock_display = stock_df.copy()

    if selected_sector != "All":
        stock_display = stock_display[
            stock_display["Sector"] == selected_sector
        ]

    if search_text:

        stock_display = stock_display[
            stock_display["Ticker"].str.contains(
                search_text,
                case=False,
                na=False
            )
            |
            stock_display["Company"].str.contains(
                search_text,
                case=False,
                na=False
            )
        ]

    company_list = sorted(
        stock_display["Ticker"]
        .dropna()
        .unique()
        .tolist()
    )

    if company_list:

        selected_company = st.selectbox(
            "Select a Company",
            company_list
        )

        company = stock_display[
            stock_display["Ticker"] == selected_company
        ].iloc[0]

        st.header(company["Company"])
        st.caption(company["Sector"])

        # ==================================================
        # DATA QUALITY NOTICE
        # ==================================================

        data_quality = company.get(
            "Data Quality",
            "OK"
        )

        if (
            pd.notna(data_quality)
            and data_quality != "OK"
        ):
            st.warning(
                f"⚠️ Data Quality Review: {data_quality.replace('REVIEW: ', '')}. "
                "This value is unusually large and should be verified before "
                "being used for interpretation. Money Lab preserves the "
                "source-derived value rather than automatically changing it."
            )

        st.divider()
        # ==================================================
        # COMPANY OVERVIEW
        # ==================================================

        st.subheader("📊 Company Overview")

        overview1, overview2 = st.columns(2)

        with overview1:

            st.metric(
                "Latest Close",
                f"${company['Latest Close']:.2f}"
            )

            st.metric(
                "52 Week High",
                f"${company['52 Week High']:.2f}"
                if pd.notna(company["52 Week High"])
                else "N/A"
            )

            st.metric(
                "Average Volume",
                company["Average Volume"]
            )

        with overview2:

            st.metric(
                "Market Cap",
                company["Market Cap"]
            )

            st.metric(
                "52 Week Low",
                f"${company['52 Week Low']:.2f}"
                if pd.notna(company["52 Week Low"])
                else "N/A"
            )

        st.divider()

        # ==================================================
        # PERFORMANCE
        # ==================================================

        st.subheader("📈 Performance")

        perf1, perf2, perf3, perf4 = st.columns(4)

        with perf1:
            st.metric(
                "1 Month",
                f"{company['1M Return %']}%"
            )

        with perf2:
            st.metric(
                "3 Month",
                f"{company['3M Return %']}%"
            )

        with perf3:
            st.metric(
                "6 Month",
                f"{company['6M Return %']}%"
            )

        with perf4:
            st.metric(
                "1 Year",
                f"{company['1Y Return %']}%"
            )

        st.divider()

        # ==================================================
        # VALUATION
        # ==================================================

        st.subheader("💰 Valuation")

        value1, value2 = st.columns(2)

        with value1:

            pe_ratio = company["P/E Ratio"]

            st.metric(
                "P/E Ratio",
                "N/A" if pd.isna(pe_ratio) else pe_ratio
            )

        with value2:

            dividend = company["Dividend Yield"]

            st.metric(
                "Dividend Yield",
                "N/A" if pd.isna(dividend) else dividend
            )

        st.divider()

        # ==================================================
        # BUSINESS SUMMARY
        # ==================================================

        st.subheader("📝 Business Summary")

        summary = company["Business Summary"]

        if pd.notna(summary) and str(summary).strip():

            st.write(summary)

        else:

            st.info(
                "Business summary unavailable."
            )

        st.divider()

        # ==================================================
        # STOCK TABLE
        # ==================================================

        stock_table = stock_display.copy()

        if "Date" in stock_table.columns:

            stock_table = stock_table.drop(
                columns=["Date"]
            )

        st.subheader("Stock Performance")

        st.dataframe(
            stock_table,
            hide_index=True,
            width="stretch"
        )

    else:

        st.warning(
            "No companies match the selected filters."
        )

# ==================================================
# ETF PAGE
# ==================================================

elif page == "📊 ETFs":

    st.title("📊 ETF Research")
    st.caption(
        "Compare the ETFs currently tracked by Money Lab."
    )

    st.subheader("ETF Performance")

    st.bar_chart(
        etf_df.sort_values(
            "1Y Return %",
            ascending=True
        ),
        x="Ticker",
        y="1Y Return %",
        horizontal=True
    )

    st.dataframe(
        etf_df,
        hide_index=True,
        width="stretch"
    )

# ==================================================
# SECTORS PAGE
# ==================================================

elif page == "🏭 Sectors":

    st.title("🏭 Sector Research")
    st.caption(
        "Compare the sectors represented by the tracked stocks."
    )

    st.subheader("Sector Performance")

    st.bar_chart(
        sector_df.sort_values(
            "Average_1Y_Return",
            ascending=True
        ),
        x="Sector",
        y="Average_1Y_Return",
        horizontal=True
    )

    st.dataframe(
        sector_df,
        hide_index=True,
        width="stretch"
    )
    # ==================================================
# 5C ANALYSIS PAGE
# ==================================================

elif page == "⭐ 5C Analysis":

    st.title("⭐ ECG 5C Analysis")
    st.caption(
        "A structured framework for organizing investment research."
    )

    selected_company = st.selectbox(
        "Select a Company",
        sorted(
            stock_df["Ticker"]
            .dropna()
            .unique()
            .tolist()
        ),
        key="five_c_company"
    )

    company = stock_df[
        stock_df["Ticker"] == selected_company
    ].iloc[0]

    st.header(company["Company"])
    st.caption(company["Sector"])

    st.divider()

    # ==================================================
    # COMPANY
    # ==================================================

    st.subheader("🏢 Company")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Market Cap",
            company["Market Cap"]
        )

        st.metric(
            "Latest Close",
            f"${company['Latest Close']:.2f}"
        )

    with col2:

        pe_ratio = company["P/E Ratio"]

        st.metric(
            "P/E Ratio",
            "N/A" if pd.isna(pe_ratio) else pe_ratio
        )

        dividend = company["Dividend Yield"]

        st.metric(
            "Dividend Yield",
            "N/A" if pd.isna(dividend) else dividend
        )

    st.write(
        company["Business Summary"]
        if pd.notna(company["Business Summary"])
        else "Business summary unavailable."
    )

    st.divider()

    # ==================================================
    # CUSTOMERS
    # ==================================================

    st.subheader("👥 Customers")

    st.caption(
        "Business-demand and operating-performance indicators."
    )

    customer1, customer2 = st.columns(2)

    with customer1:

        revenue_growth = company["Revenue Growth"]

        st.metric(
            "Revenue Growth",
            "N/A" if pd.isna(revenue_growth) else revenue_growth,
            help="Shows whether the company's revenue is increasing or decreasing."
        )

        profit_margin = company["Profit Margin"]

        st.metric(
            "Profit Margin",
            "N/A" if pd.isna(profit_margin) else profit_margin,
            help="Shows how much of the company's revenue becomes profit."
        )

    with customer2:

        earnings_growth = company["Earnings Growth"]

        st.metric(
            "Earnings Growth",
            "N/A" if pd.isna(earnings_growth) else earnings_growth,
            help="Shows whether the company's earnings are increasing or decreasing."
        )

        operating_margin = company["Operating Margin"]

        st.metric(
            "Operating Margin",
            "N/A" if pd.isna(operating_margin) else operating_margin,
            help="Shows how efficiently the company's core operations generate profit."
        )

    st.info(
        "These metrics are used as indicators of customer demand and "
        "business performance. They do not represent direct customer-count data."
    )

    st.divider()

    # ==================================================
    # COMPETITORS
    # ==================================================

    st.subheader("⚔️ Competitors")

    st.caption(
        "Compare the selected company with closer S&P 500 "
        "industry peers and its broader GICS sector."
    )

    # ==================================================
    # INDUSTRY COMPARISON
    # ==================================================

    st.write("#### Industry Comparison")

    company_industry = company["Industry"]

    st.caption(
        f"GICS Sub-Industry: {company_industry}"
    )

    # Get S&P 500 companies in the same industry
    industry_peers = stock_df[
        stock_df["Industry"] == company_industry
    ].copy()

    # Rank industry companies by 1-year return
    industry_peers = industry_peers.sort_values(
        by="1Y Return %",
        ascending=False
    ).reset_index(drop=True)

    industry_peers["Industry Rank"] = range(
        1,
        len(industry_peers) + 1
    )

    # Find selected company's industry rank
    company_industry_row = industry_peers[
        industry_peers["Ticker"] == selected_company
    ]

    if not company_industry_row.empty:

        company_industry_rank = int(
            company_industry_row.iloc[0]["Industry Rank"]
        )

    else:

        company_industry_rank = None

    # Remove selected company when calculating peer averages
    industry_peer_group = industry_peers[
        industry_peers["Ticker"] != selected_company
    ].copy()

    industry1, industry2 = st.columns(2)

    with industry1:

        st.metric(
            "S&P 500 Industry Rank (Available Data)",
            (
                f"#{company_industry_rank} of {len(industry_peers)}"
                if company_industry_rank is not None
                else "N/A"
            ),
            help=(
                "Ranks the selected company by 1-year return "
                "against S&P 500 companies in the same GICS "
                "sub-industry."
            )
        )

        st.metric(
            "Company 1Y Return",
            f"{company['1Y Return %']}%"
        )

    with industry2:

        if not industry_peer_group.empty:

            industry_average_return = round(
                industry_peer_group["1Y Return %"].mean(),
                2
            )

            st.metric(
                "Industry Peer Average 1Y Return",
                f"{industry_average_return}%"
            )

            best_industry_peer = industry_peer_group.iloc[0]

            st.metric(
                "Best Performing Industry Peer",
                best_industry_peer["Ticker"],
                f"{best_industry_peer['1Y Return %']}%"
            )

        else:

            industry_average_return = None

            st.metric(
                "Industry Peer Average 1Y Return",
                "N/A"
            )

            st.metric(
                "Best Performing Industry Peer",
                "N/A"
            )

    # --------------------------------------------------
    # Industry Relative Performance
    # --------------------------------------------------

    if industry_average_return is not None:

        industry_relative_return = round(
            company["1Y Return %"] - industry_average_return,
            2
        )

        st.metric(
            "Return vs Industry Peer Average",
            f"{industry_relative_return:+.2f} percentage points",
            help=(
                "Selected company's 1-year return minus the "
                "average 1-year return of other S&P 500 companies "
                "in the same GICS sub-industry."
            )
        )

    # --------------------------------------------------
    # Industry P/E Comparison
    # --------------------------------------------------

    company_pe = pd.to_numeric(
        pd.Series([company["P/E Ratio"]]),
        errors="coerce"
    ).iloc[0]

    industry_pe_values = pd.to_numeric(
        industry_peer_group["P/E Ratio"],
        errors="coerce"
    ).dropna()

    if (
        pd.notna(company_pe)
        and not industry_pe_values.empty
    ):

        industry_average_pe = round(
            industry_pe_values.mean(),
            2
        )

        pe1, pe2 = st.columns(2)

        with pe1:

            st.metric(
                "Company P/E",
                round(company_pe, 2)
            )

        with pe2:

            st.metric(
                "Industry Peer Average P/E",
                industry_average_pe
            )

    # --------------------------------------------------
    # Industry Peer Table
    # --------------------------------------------------

    st.write("#### S&P 500 Industry Peers")

    industry_table = industry_peers[[
        "Industry Rank",
        "Ticker",
        "Company",
        "1Y Return %",
        "P/E Ratio",
        "Market Cap"
    ]]

    st.dataframe(
        industry_table,
        hide_index=True,
        width="stretch"
    )

    st.divider()

    # ==================================================
    # BROADER SECTOR POSITION
    # ==================================================

    st.write("#### Broader Sector Position")

    st.caption(
        f"GICS Sector: {company['Sector']}"
    )

    # Get all S&P 500 companies in the same sector
    sector_peers = stock_df[
        stock_df["Sector"] == company["Sector"]
    ].copy()

    # Rank sector companies by 1-year return
    sector_peers = sector_peers.sort_values(
        by="1Y Return %",
        ascending=False
    ).reset_index(drop=True)

    sector_peers["Sector Rank"] = range(
        1,
        len(sector_peers) + 1
    )

    company_sector_row = sector_peers[
        sector_peers["Ticker"] == selected_company
    ]

    if not company_sector_row.empty:

        company_sector_rank = int(
            company_sector_row.iloc[0]["Sector Rank"]
        )

    else:

        company_sector_rank = None

    # Other sector companies
    sector_peer_group = sector_peers[
        sector_peers["Ticker"] != selected_company
    ].copy()

    sector1, sector2, sector3 = st.columns(3)

    with sector1:

        st.metric(
            "S&P 500 Sector Rank (Available Data)",
            (
                f"#{company_sector_rank} of {len(sector_peers)}"
                if company_sector_rank is not None
                else "N/A"
            ),
            help=(
                "Ranks the selected company by 1-year return "
                "against S&P 500 companies in the same GICS sector."
            )
        )

    with sector2:

        if not sector_peer_group.empty:

            sector_average_return = round(
                sector_peer_group["1Y Return %"].mean(),
                2
            )

            st.metric(
                "Sector Peer Average 1Y Return",
                f"{sector_average_return}%"
            )

        else:

            sector_average_return = None

            st.metric(
                "Sector Peer Average 1Y Return",
                "N/A"
            )

    with sector3:

        if sector_average_return is not None:

            sector_relative_return = round(
                company["1Y Return %"] - sector_average_return,
                2
            )

            st.metric(
                "Return vs Sector Peer Average",
                f"{sector_relative_return:+.2f} pts"
            )

        else:

            st.metric(
                "Return vs Sector Peer Average",
                "N/A"
            )

    # --------------------------------------------------
    # Sector Leader
    # --------------------------------------------------

    if not sector_peer_group.empty:

        best_sector_peer = sector_peer_group.iloc[0]

        st.metric(
            "Best Performing S&P 500 Sector Peer",
            best_sector_peer["Ticker"],
            f"{best_sector_peer['1Y Return %']}%"
        )

    # --------------------------------------------------
    # Sector Table
    # --------------------------------------------------

    with st.expander("View S&P 500 Sector Companies"):

        sector_table = sector_peers[[
            "Sector Rank",
            "Ticker",
            "Company",
            "Industry",
            "1Y Return %",
            "P/E Ratio",
            "Market Cap"
        ]]

        st.dataframe(
            sector_table,
            hide_index=True,
            width="stretch"
        )

    st.divider()

    # ==================================================
    # COLLABORATORS
    # ==================================================

    st.subheader("🤝 Collaborators")

    st.caption(
        "Ownership and market-participation indicators surrounding the company."
    )

    collaborator1, collaborator2, collaborator3 = st.columns(3)

    with collaborator1:

        institutional_ownership = company["Institutional Ownership"]

        st.metric(
            "Institutional Ownership",
            "N/A"
            if pd.isna(institutional_ownership)
            else institutional_ownership,
            help=(
                "Percentage of company shares held by institutions "
                "such as investment firms, mutual funds, pension funds, "
                "and other large professional investors."
            )
        )
    # --------------------------------------------------
    # Institutional Ownership Source Caution
    # --------------------------------------------------

    ownership_review = company.get(
        "Institutional Ownership Review",
        ""
    )

    if (
        pd.notna(ownership_review)
        and ownership_review == "REVIEW"
    ):
        st.warning(
            "⚠️ Institutional Ownership Source Caution: "
            "The source-reported institutional ownership value exceeds 100%. "
            "Money Lab preserves the reported value, but it should be "
            "interpreted with caution rather than treated as a literal "
            "ownership percentage without additional verification."
        )
    with collaborator2:

        insider_ownership = company["Insider Ownership"]

        st.metric(
            "Insider Ownership",
            "N/A"
            if pd.isna(insider_ownership)
            else insider_ownership,
            help=(
                "Percentage of company shares held by insiders such as "
                "executives, directors, and other company-related stakeholders."
            )
        )

    with collaborator3:

        average_volume = company["Average Volume"]

        st.metric(
            "Average Daily Volume",
            "N/A"
            if pd.isna(average_volume)
            else average_volume,
            help=(
                "Average number of shares traded each day. "
                "Higher volume generally indicates greater trading activity "
                "and market liquidity."
            )
        )

    st.info(
        "For Money Lab v1.0, Collaborators focuses on ownership and "
        "market participation. Future versions may expand this section "
        "to include major institutional holders, ETF exposure, suppliers, "
        "strategic partners, and analyst coverage."
    )

    st.divider()

    # ==================================================
    # CONTEXT
    # ==================================================

    st.subheader("🌎 Context")

    st.caption(
        "Broader market and sector conditions surrounding the selected company."
    )

    # --------------------------------------------------
    # Selected company's sector data
    # --------------------------------------------------

    company_sector_row = sector_df[
        sector_df["Sector"] == company["Sector"]
    ]

    if not company_sector_row.empty:

        company_sector_return = float(
            company_sector_row.iloc[0]["Average_1Y_Return"]
        )

    else:

        company_sector_return = None

    # --------------------------------------------------
    # Best tracked sector
    # --------------------------------------------------

    best_sector = sector_df.iloc[0]

    # --------------------------------------------------
    # Best tracked ETF
    # --------------------------------------------------

    best_etf = etf_df.iloc[0]

    # --------------------------------------------------
    # Company vs sector
    # --------------------------------------------------

    company_return = float(
        company["1Y Return %"]
    )

    if company_sector_return is not None:

        return_vs_sector = round(
            company_return - company_sector_return,
            2
        )

    else:

        return_vs_sector = None

    # --------------------------------------------------
    # Main Context Metrics
    # --------------------------------------------------

    context1, context2, context3 = st.columns(3)

    with context1:

        st.metric(
            "Company 1Y Return",
            f"{company_return:.2f}%"
        )

    with context2:

        st.metric(
            "S&P 500 Sector Avg 1Y Return",
            (
                f"{company_sector_return:.2f}%"
                if company_sector_return is not None
                else "N/A"
            ),
            help=(
                "Average 1-year return of available S&P 500 companies "
                "in the selected company's GICS sector."
            )
        )

    with context3:

        st.metric(
            "Return vs Sector",
            (
                f"{return_vs_sector:+.2f} percentage points"
                if return_vs_sector is not None
                else "N/A"
            ),
            help=(
                "Selected company's 1-year return minus the average "
                "1-year return of available S&P 500 companies "
                "in the same GICS sector"
            )
        )

    # --------------------------------------------------
    # Market Leadership Context
    # --------------------------------------------------

    st.write("#### Market Leadership")

    market1, market2 = st.columns(2)

    with market1:

        st.metric(
            "Best Performing S&P 500 Sector",
            best_sector["Sector"],
            f"{best_sector['Average_1Y_Return']}%"
        )

    with market2:

        st.metric(
            "Best Performing Tracked ETF",
            best_etf["Ticker"],
            f"{best_etf['1Y Return %']}%"
        )

    # --------------------------------------------------
    # 52 Week Position
    # --------------------------------------------------

    st.write("#### 52 Week Price Context")

    latest_close = float(
        company["Latest Close"]
    )

    high = company["52 Week High"]
    low = company["52 Week Low"]

    price1, price2, price3 = st.columns(3)

    with price1:

        st.metric(
            "Latest Close",
            f"${latest_close:.2f}"
        )

    with price2:

        st.metric(
            "52 Week High",
            (
                f"${high:.2f}"
                if pd.notna(high)
                else "N/A"
            )
        )

    with price3:

        st.metric(
            "52 Week Low",
            (
                f"${low:.2f}"
                if pd.notna(low)
                else "N/A"
            )
        )

    # --------------------------------------------------
    # Position within 52-week range
    # --------------------------------------------------

    if pd.notna(high) and pd.notna(low) and high != low:

        range_position = round(
            ((latest_close - low) / (high - low)) * 100,
            2
        )

        st.metric(
            "Position Within 52 Week Range",
            f"{range_position:.2f}%",
            help=(
                "Shows where the latest closing price sits between "
                "the 52-week low and 52-week high. "
                "0% means near the low and 100% means near the high."
            )
        )

    st.info(
        "For Money Lab v1.0, Context evaluates company performance "
        "relative to its S&P 500 GICS sector, broader market leadership, "
        "and the company's current position within its 52-week price range. "
        "Future versions may add interest rates, inflation, economic indicators, "
        "market breadth, and other macroeconomic data."
    )

    st.divider()

    # ==================================================
    # PROJECT STATUS
    # ==================================================

    st.success(
        """
    ✅ ECG 5C Framework — Version 1.0

    ✅ Company — Company profile and valuation metrics

    ✅ Customers — Growth and operating-performance indicators

    ✅ Competitors — Industry peer and broader sector comparison

    ✅ Collaborators — Ownership and market-participation indicators

    ✅ Context — Sector, market leadership, and 52-week price context
        """
    )