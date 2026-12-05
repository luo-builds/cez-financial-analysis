import csv
from pathlib import Path
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
with (p/"actuals.csv").open() as f:
    rows=[{k:int(v) for k,v in r.items()} for r in csv.DictReader(f)]
years=[r["year"] for r in rows]
fig,ax=plt.subplots(figsize=(8,4))
for label,values in [("EBITDA",[r["ebitda"] for r in rows]),("Operating cash flow",[r["operating_cash_flow"] for r in rows]),("OCF less capex",[r["operating_cash_flow"]-r["capex_outflow"] for r in rows])]:
    ax.plot(years,[v/1000 for v in values],marker="o",label=label)
ax.axhline(0,color="gray",linewidth=.7)
ax.set_xticks(years);ax.set_ylabel("CZK billion");ax.set_title("CEZ Group | Earnings and cash generation");ax.legend(frameon=False)
fig.tight_layout();fig.savefig(p/"performance.png",dpi=150)
