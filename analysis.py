"""Reproduce the financial indicators and hypothetical stress cases.

The analysis uses only the Python standard library.
"""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(name, records):
    with (ROOT / name).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)


def main():
    actuals = [{key: int(value) for key, value in row.items()} for row in read("actuals.csv")]
    assert [row["year"] for row in actuals] == list(range(2021, 2026))
    assert all(
        row["revenue"] > 0 and row["ebitda"] > 0 and row["capex_outflow"] >= 0
        for row in actuals
    )

    results = []
    for index, row in enumerate(actuals):
        net_debt_proxy = row["financial_debt"] - row["cash"]
        results.append(
            {
                "year": row["year"],
                "revenue_growth": (
                    round(row["revenue"] / actuals[index - 1]["revenue"] - 1, 6)
                    if index
                    else ""
                ),
                "ebitda_margin": round(row["ebitda"] / row["revenue"], 6),
                "ebit_margin": round(row["ebit"] / row["revenue"], 6),
                "net_income_margin": round(row["net_income"] / row["revenue"], 6),
                "cash_flow_proxy": row["operating_cash_flow"] - row["capex_outflow"],
                "net_debt_proxy": net_debt_proxy,
                "leverage_proxy": round(net_debt_proxy / row["ebitda"], 6),
                "ocf_to_ebitda": round(row["operating_cash_flow"] / row["ebitda"], 6),
            }
        )
    write("historical_metrics.csv", results)

    cases = []
    for scenario in read("scenarios.csv"):
        revenue = actuals[-1]["revenue"] * (1 + float(scenario["revenue_growth"]))
        ebitda = revenue * float(scenario["ebitda_margin"])
        operating_cash_flow = ebitda * float(scenario["ocf_to_ebitda"])
        capex = float(scenario["capex_outflow"])
        cases.append(
            {
                "scenario": scenario["scenario"],
                "revenue": round(revenue, 2),
                "ebitda": round(ebitda, 2),
                "operating_cash_flow": round(operating_cash_flow, 2),
                "capex_outflow": capex,
                "cash_flow_proxy": round(operating_cash_flow - capex, 2),
                "opening_net_debt_to_scenario_ebitda": round(
                    results[-1]["net_debt_proxy"] / ebitda, 6
                ),
            }
        )
    write("scenario_results.csv", cases)

    assert results[-1]["cash_flow_proxy"] == 8073
    assert results[-1]["net_debt_proxy"] == 231490
    assert cases[0]["cash_flow_proxy"] < cases[1]["cash_flow_proxy"] < cases[2]["cash_flow_proxy"]
    print("Checks passed: years, signs, FY2025 arithmetic, scenario ordering.")


if __name__ == "__main__":
    main()
