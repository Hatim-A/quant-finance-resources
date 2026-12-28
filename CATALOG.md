# Resource directory

Generated from [resources.json](data/resources.json). See the [research guide](README.md) for query examples and inclusion criteria.

## Market data and filings

| Resource | Interface | Research use | Check before use |
| --- | --- | --- | --- |
| [Alpha Vantage](<https://www.alphavantage.co/>) | api | Query time series and technical indicators through a keyed API. | Check the entitlement and request budget for the chosen endpoint. |
| [Feel.cash stock perp funding (CSV)](<https://feel.cash/research/feel-equity-perps-weekend-funding-2026-12.csv>) | dataset | Compare how often longs paid funding with their net funding cost for seven equity perpetuals over four December 2026 weekends. | Each row covers 48 hours at constant dollar exposure. Separate Christmas from the other weekends. All seven contracts share one operator. |
| [Financial Modeling Prep](<https://site.financialmodelingprep.com/developer/docs>) | api | Obtain company financial statements and other market data through documented endpoints. | Distinguish fiscal period end from the date a filing became public. |
| [Finnhub](<https://finnhub.io/>) | api | Query documented company, price and news endpoints. | Entitlements and coverage differ by exchange and endpoint. |
| [Intrinio](<https://intrinio.com/>) | api | Discover separately licensed feeds of security prices and fundamentals. | Confirm the exact feed, permitted use and delivery latency. |
| [Kaggle financial datasets](<https://www.kaggle.com/datasets?search=finance>) | web | Discover user-published finance datasets and versioned downloads. | Check the original source, license and date range of each upload. |
| [Kenneth French Data Library](<https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html>) | dataset | Download factor returns and research portfolios from the author's data library. | Match market, frequency and units and retain the release used in replication. |
| [Kibot](<https://www.kibot.com/>) | dataset | Obtain historical tick and bar files for market research. | Verify trading hours, timezone and adjustment policy for each file. |
| [Massive](<https://massive.com/docs>) | api | Look up market-specific REST endpoints, reference data and trade aggregates. | Document the market, timestamp convention and adjustment setting for each query. |
| [Massive crypto REST API](<https://massive.com/docs/rest/crypto/overview>) | api | Access crypto trades and bars through market-specific REST endpoints. | Define UTC session boundaries and check the contributing venues. |
| [Nasdaq Data Link](<https://data.nasdaq.com/>) | api | Discover financial and alternative datasets by publisher and database code. | Coverage, entitlements and download formats vary by product. |
| [Norgate Data](<https://norgatedata.com/>) | dataset | Research historical prices and index membership using vendor datasets. | Verify the subscription covers delisted names and the required membership history. |
| [SEC EDGAR data APIs](<https://www.sec.gov/search-filings/edgar-application-programming-interfaces>) | api | Retrieve US filing submissions and standardized company facts from the SEC. | Align by filing acceptance and verify units, periods and taxonomy concepts. |
| [Tiingo](<https://www.tiingo.com/>) | api | Source historical equity prices and instrument metadata. | Record adjusted versus raw fields and the coverage dates for each symbol. |
| [Wharton Research Data Services](<https://wrds-www.wharton.upenn.edu/>) | web | Access institutional research datasets through a common platform. | Institutional access and vendor permissions vary by dataset. |
| [yfinance](<https://github.com/ranaroussi/yfinance>) | library | Retrieve Yahoo Finance histories and corporate actions through a community client. | The client is unofficial. Check upstream use terms and pin adjustment settings. |

## Economic indicators and vintages

| Resource | Interface | Research use | Check before use |
| --- | --- | --- | --- |
| [ALFRED](<https://alfred.stlouisfed.org/>) | web | Retrieve historical vintages of economic series as previously published. | Select a vintage available on the research date and record the retrieval date. |
| [ECB Data Portal](<https://data.ecb.europa.eu/>) | web | Locate ECB series keys, euro-area monetary statistics and metadata. | Keep the full series key, units and frequency with exported values. |
| [FRED](<https://fred.stlouisfed.org/>) | web | Compare economic time series, units and release metadata in a browser. | Inspect the series source, seasonal adjustment and revision policy. |
| [FRED API](<https://fred.stlouisfed.org/docs/api/fred/>) | api | Query FRED observations and metadata programmatically. | The API requires a key. For historical simulations specify the real-time period. |
| [FRED-MD and FRED-QD](<https://www.stlouisfed.org/research/economists/mccracken/fred-databases>) | dataset | Download monthly and quarterly US macro panels for empirical research. | Match the vintage to the forecast date and apply the series transformation codes. |
| [MacroDial](<https://macrodial.org/dashboard>) | web | Inspect the daily US macro conditions score and its component modules. | Read the factor definitions before interpreting changes in the composite. |
| [OECD Data Explorer](<https://data-explorer.oecd.org/>) | web | Browse OECD datasets and inspect series dimensions before extraction. | A value can change meaning with a different price basis or unit. |
| [Trading Economics](<https://tradingeconomics.com/>) | web | Look up economic releases, calendars and forecasts across countries. | Separate survey forecasts from released and subsequently revised observations. |
| [UN System Data Commons](<https://data.un.org/>) | web | Explore statistics across UN data providers. | Retain the originating agency and indicator definition for each series. |
| [World Bank Open Data](<https://data.worldbank.org/>) | web | Compare country-level indicators and inspect their definitions. | Country aggregates, missing observations and revisions affect comparability. |

## Backtesting and paper trading

| Resource | Interface | Research use | Check before use |
| --- | --- | --- | --- |
| [Backtrader](<https://github.com/mementum/backtrader>) | library | Replay strategies against bar feeds with configurable broker and order models. | Review order timing, commissions and slippage before comparing results. |
| [bt](<https://github.com/pmorissette/bt>) | library | Compose portfolio allocation and rebalance rules in reusable trees. | Verify weight timing and transaction-cost assumptions at each rebalance. |
| [fastquant](<https://github.com/enzoampil/fastquant>) | library | Run parameter sweeps over Backtrader strategies. | Keep a holdout period separate from the parameter search. |
| [LEAN](<https://github.com/QuantConnect/Lean>) | library | Use the QuantConnect engine to simulate multi-asset strategies and brokerage models. | Configure fill and fee models per instrument and check data entitlements. |
| [TradingView Paper Trading](<https://www.tradingview.com/support/solutions/43000516466-paper-trading-main-functionality/>) | web | Practice order entry and inspect positions in a simulated account. | Check the quote delay and commission assumptions for the instrument. |
| [Zipline Reloaded](<https://github.com/stefan-jansen/zipline-reloaded>) | library | Run event-driven US-equity research with ingestible data bundles. | Record the bundle version, calendar and corporate-action adjustments. |

## Pricing, portfolio and risk analytics

| Resource | Interface | Research use | Check before use |
| --- | --- | --- | --- |
| [AlphaQuery](<https://www.alphaquery.com/>) | web | Look up equity and options metrics for cross-sectional analysis. | Record the observation date and metric definition for repeatable comparisons. |
| [Finviz screener](<https://finviz.com/screener/stocks?v=111>) | web | Filter stocks by fundamental, technical and descriptive characteristics. | A current screen does not reconstruct the universe on a past date. |
| [MarketXLS](<https://marketxls.com/>) | spreadsheet | Research securities and options from Excel using the vendor add-in. | Confirm workbook compatibility and subscription requirements. |
| [OpenBB](<https://github.com/openbq-org/OpenBB>) | library | Access research datasets through an extensible provider interface. | Extensions have independent credentials, coverage and licensing. |
| [pandas-datareader](<https://github.com/pydata/pandas-datareader>) | library | Load data from provider-specific readers into pandas. | Test each upstream adapter independently of the installed library version. |
| [pyfolio-reloaded](<https://github.com/stefan-jansen/pyfolio-reloaded>) | library | Generate performance and risk tear sheets from strategy returns. | Align benchmark frequency and returns after costs before interpreting metrics. |
| [QuantLib](<https://github.com/lballabio/QuantLib>) | library | Build curves, price derivatives and inspect risk sensitivities. | Specify conventions, calendars, evaluation date and the curve inputs explicitly. |
| [quantmod](<https://cran.r-project.org/web/packages/quantmod/index.html>) | library | Import and chart financial time series in R. | Data availability and symbol conventions depend on the chosen provider. |
| [TA-Lib Python](<https://github.com/TA-Lib/ta-lib-python>) | library | Compute technical indicators using the Python bindings for TA-Lib. | Preserve warm-up and missing values when aligning features with return labels. |

## News, papers and research

| Resource | Interface | Research use | Check before use |
| --- | --- | --- | --- |
| [AlgoTrading101](<https://algotrading101.com/>) | web | Read worked examples of algorithmic trading tools and workflows. | Recheck current API syntax and provider permissions before running older examples. |
| [arXiv quantitative finance](<https://arxiv.org/list/q-fin/new>) | web | Follow new submissions across quantitative finance categories. | Cite the version reviewed and distinguish preprints from peer-reviewed work. |
| [Benzinga](<https://www.benzinga.com/>) | web | Find company announcements and editorial news for event research. | Use original publication times and check syndication rights. |
| [FT Markets Data](<https://markets.ft.com/data>) | web | Inspect instrument pages and market summaries for reporting context. | Check quote-delay notices and usage rights before incorporating figures. |
| [Seeking Alpha](<https://seekingalpha.com/>) | web | Compare investment theses, earnings coverage and contributor commentary. | Distinguish author opinion from reported facts and record publication time. |
| [SSRN](<https://www.ssrn.com/>) | web | Find working papers in financial economics and investment research. | Check the posted version and whether a later journal article exists. |
| [Tiingo News](<https://www.tiingo.com/documentation/news>) | api | Retrieve company news for text analysis through the Tiingo news interface. | Preserve publication time and resolve duplicate stories before aggregating sentiment. |
