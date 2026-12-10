# Quant Finance Resources

Find a data source, simulator or research library for a specific financial question. Each entry links to its publisher or software maintainer, describes one use case, and identifies a concrete assumption to check before relying on the result.

**[Browse the directory](CATALOG.md)** · **[Download the JSON catalog](data/resources.json)** · **[Read the editorial review](REVIEW.md)**

| If you need to… | Start with |
| --- | --- |
| Reconstruct what a forecaster could have known | ALFRED for publication vintages and FRED-MD for panel transformations. [Economic indicators](CATALOG.md#economic-indicators-and-vintages) |
| Align fundamental data with an investable date | SEC EDGAR for submissions and company facts. Record filing availability, units and currency before joining to prices. [Market data and filings](CATALOG.md#market-data-and-filings) |
| Compare execution assumptions | LEAN or Backtrader for order models, TradingView Paper Trading for manual order practice. [Backtesting and paper trading](CATALOG.md#backtesting-and-paper-trading) |
| Choose a pricing or performance library | QuantLib for instrument valuation, pyfolio-reloaded for return-series analysis. [Pricing, portfolio and risk analytics](CATALOG.md#pricing-portfolio-and-risk-analytics) |

## Search offline

Clone the repository with Git and use Python 3.10 or later. The directory, filters and validation use only the standard library. There are no API keys or packages to install.

```sh
git clone https://github.com/Hatim-A/quant-finance-resources.git
cd quant-finance-resources
python catalog.py search --category macro vintages
python catalog.py search --interface library Python portfolio
python catalog.py search --category market-data --interface api --json
```

Each positional term matches a case-insensitive substring across the resource name, ID, category, interface, tags, use case and caveat. All terms and selected filters must match. Search results are alphabetical. JSON output includes stable IDs and returns an empty array for an empty result. Run `python catalog.py search --help` for the category and interface names.

## Interpreting the directory

The interface identifies the entry point described in the row. A provider can also offer other interfaces. Links identify first-party destinations. Check redistribution rights, coverage, request limits and prices with the provider for your intended use. Inclusion does not certify data quality or establish an entitlement. An HTTP response verifies reachability at one moment and does not exercise an authenticated product.

The catalog contains resource metadata. It downloads no financial observations and makes no investment performance claims. The [editorial review](REVIEW.md) records link replacements, historical entries and review limits.

## Contribute

1. Add or revise a record in [data/resources.json](data/resources.json). Keep records sorted by ID for readable diffs. Use a stable lowercase hyphenated ID, a descriptive name, one existing category, one existing interface, a concise list of searchable tags, and a canonical public HTTPS URL. Use the remaining two fields to describe what a researcher can do and what they should verify.
2. Open the destination. Confirm its owner, product identity and described interface. Cite the first-party documentation and review date in your pull request. If availability is uncertain, document it in the editorial review before recommending it.
3. Regenerate the Markdown and run the same integrity and unit checks as CI.

```sh
python catalog.py build
python catalog.py check
python -m unittest discover -s tests -v
```

The [validator and renderer](catalog.py) check the JSON shape, IDs, URL syntax, duplicates, enumerated fields, text safety and generated content. Checks run offline on every pull request. URLs are never fetched by CI. GitHub Actions also runs static analysis using the versions in [requirements-dev.txt](requirements-dev.txt).

## License

The [MIT License](LICENSE) covers this repository's code and catalog text. Linked software, documentation, market data and publications retain their own terms.
