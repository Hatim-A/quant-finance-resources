# Editorial review

The source list at [beba3f6](https://github.com/Hatim-A/quant-finance-resources/tree/beba3f68f9a1c9c93c3af4321697117cf52e56c7) contained 54 rows across eight tables. A review on 2026-12-09 checked destinations against publisher or repository pages. The machine-readable catalog carries forward 44 of those entries, including the community-contributed MacroDial dashboard. Three additions cover publication vintages, primary filings and reproducible factor benchmarks. Each of the other ten original entries is recorded below.

## Changes to existing records

- Zipline and pyfolio link to their Reloaded projects. Historical implementations remain available under [Zipline](https://github.com/quantopian/zipline) and [pyfolio](https://github.com/quantopian/pyfolio).
- Backtrader links to its upstream repository. TA-Lib links to the Python binding under its maintained organization. [Backtrader](https://github.com/mementum/backtrader) · [TA-Lib Python](https://github.com/TA-Lib/ta-lib-python)
- Quandl now points to Nasdaq Data Link. The two Polygon entries point to Massive's API documentation and crypto endpoints. [Nasdaq Data Link](https://data.nasdaq.com/) · [Massive documentation](https://massive.com/docs) · [Crypto endpoints](https://massive.com/docs/rest/crypto/overview)
- The ECB Statistical Data Warehouse entry links to the ECB Data Portal and OECD Data points to OECD Data Explorer. FRED's interactive site and its authenticated API have separate entries. [ECB](https://data.ecb.europa.eu/) · [OECD](https://data-explorer.oecd.org/) · [FRED API](https://fred.stlouisfed.org/docs/api/fred/)
- OpenBB's listing describes its provider-based platform. MarketXLS is listed as an Excel add-in. AlphaQuery is listed as a website. The previously claimed sandbox and public API could not be corroborated on those product pages. [OpenBB](https://github.com/openbq-org/OpenBB) · [MarketXLS](https://marketxls.com/) · [AlphaQuery](https://www.alphaquery.com/)
- ALFRED, SEC EDGAR and the Kenneth French Data Library were added for research tasks where provenance matters. [ALFRED](https://alfred.stlouisfed.org/) · [EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) · [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html)

## Historical and unconfirmed entries

| Earlier listing | Review finding |
| --- | --- |
| PyAlgoTrade | GitHub marks the upstream repository archived. It remains a historical reference for reproducing older strategies. [Repository](https://github.com/gbeced/pyalgotrade) |
| investpy | The project's README warns that changes at Investing.com affect functionality. Check upstream guidance before attempting to reproduce a workflow. [Repository](https://github.com/alvarobartt/investpy) |
| IEX Cloud | The previous destination did not return usable service documentation. Existing integrations need a separately verified provider. |
| AlgoTrader Sandbox | The former vendor site redirected to Wyden's institutional platform. The landing page did not establish public sandbox access. [Wyden](https://www.wyden.io/) |
| Investopedia Simulator | The publisher did not return usable simulator content to the automated check. Access can be rechecked interactively. [Publisher](https://www.investopedia.com/simulator/) |
| Yahoo Finance News | The news destination rate-limited the check. The existing website remains a reference for manual review. [Publisher](https://finance.yahoo.com/news/) |
| Quantitative Finance journal | The publisher returned an access challenge for the current-issue page. Institutional access and paper licensing require separate review. [Publisher](https://www.tandfonline.com/toc/rquf20/current) |
| Quandl WIKI EOD | A candidate Nasdaq database endpoint returned 404. The earlier list's Kaggle link did not establish a current first-party feed or redistribution rights. |
| Quandl Zacks Fundamentals | The candidate Zacks-specific Nasdaq endpoints returned 404. The catalog retains the Nasdaq marketplace entry pending a verified product identifier. |
| MOEX API | The exchange reference endpoint was unavailable from the review environment. Current endpoint access and terms need verification. |

HTTP refusals or challenges above describe the check from this environment. They do not establish global service availability. Review used public pages, repository documentation and HTTP responses. It did not subscribe to paid feeds, test rate limits, exercise keyed endpoints or measure latency. Pricing and “real-time” labels were removed where they depended on entitlements.
