# ČEZ Group | Financial performance and risk analysis

Independent portfolio case study covering FY2021–2025. Not affiliated with ČEZ.

![Historical performance](performance.png)

## Executive summary
- FY2025 revenue declined 3.3% to CZK 333.4bn, while EBITDA was broadly flat at CZK 137.0bn (−0.3%). EBITDA margin improved from 39.9% to 41.1%.
- Operating cash flow fell from CZK 124.4bn to CZK 64.2bn (−48.4%). Operating cash flow less capex narrowed from CZK 67.6bn to CZK 8.1bn. Stable EBITDA therefore did not translate into stable cash generation.
- Financial debt less cash rose from CZK 207.3bn to CZK 231.5bn. This simplified leverage measure increased from 1.51x to 1.69x EBITDA. It is not necessarily the issuer's reported net debt ratio.
- Priority for further review: reconcile working capital, taxes, commodity-related collateral and other cash-flow movements before attributing the deterioration to underlying operating performance. Track capital spending and refinancing capacity.

## Illustrative stress test
One-year scenarios anchored to FY2025, not a current FY2026 forecast or company guidance. All figures below are CZK bn except ratios.

| Case | Revenue growth | EBITDA margin | OCF/EBITDA | Capex | EBITDA | OCF less capex | Opening debt proxy / EBITDA |
|---|---:|---:|---:|---:|---:|---:|---:|
| Downside | -10% | 30% | 40% | 60 | 90.0 | -24.0 | 2.57x |
| Base | -5% | 34% | 55% | 56 | 107.7 | 3.2 | 2.15x |
| Upside | +2% | 38% | 70% | 56 | 129.2 | 34.5 | 1.79x |

The assumptions are deliberately hypothetical, not statistically estimated. Downside negative cash generation signals a potential funding need before dividends, acquisitions and debt repayments; it is not a forecast of default.

## Files and reproduction
- `actuals.csv`: selected consolidated IFRS indicators, CZK million, with capex converted to positive outflow.
- `financial_model.xlsx`: editable Excel actuals, formulas, stress scenarios and source notes.
- `analysis.py`: Python 3 standard-library calculations and basic assertions.
- `historical_metrics.csv` and `scenario_results.csv`: generated outputs.
- `scenarios.csv`: editable Python assumptions (change Excel assumptions separately).
- `performance.png`: historical chart; `plot.py` reproduces it with matplotlib.

Run the project from this directory:

```bash
python analysis.py
python -m pip install -r requirements.txt
python plot.py
```

`analysis.py` regenerates both output CSV files and checks the year sequence, signs, FY2025 arithmetic and scenario ordering. `plot.py` regenerates `performance.png`.

## Sources and limitations
Primary data: [ČEZ Group basic financial data](https://www.cez.cz/nextcez/en/investors/shares/basic-financial-data), selected consolidated IFRS indicators, accessed 2026-12-05. The figures were checked against the [ČEZ Group Annual Financial Report 2025](https://www.cez.cz/webpublic/file/edee/ospol/fileexport/investori/vz-2025/cez-group-annual-financial-report-2025.pdf), including the selected indicators and consolidated cash-flow statement. The 2021 net-income entry displayed as 9.909 is interpreted as CZK 9,909 million, consistent with the annual report's rounded CZK 9.9 billion.

The model uses one consistent snapshot from the basic financial data table. The annual report may restate prior-year figures after purchase-price allocation or other accounting updates, so figures from different releases should not be mixed without a full refresh. This is annual-only analysis with no 2026 interim data, full statement reconciliation, segment decomposition, valuation or covenant assessment. OCF less capex is a simplified cash-flow proxy, not unlevered free cash flow. Financial debt less cash is a simplified proxy and not the issuer's reported net debt. Opening debt is held fixed in the scenario ratio.

## AI disclosure
Prepared with AI assistance. Source data, calculations, code execution and cross-file consistency were checked before publication. The project demonstrates financial analysis and independent interpretation; it does not claim professional software-development experience. Educational analysis, not investment advice.
