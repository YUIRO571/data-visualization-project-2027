import csv
import matplotlib.pyplot as plt
from collections import defaultdict

CLEAN_FILE = "cleaned-data/tin00028_cleaned_v2.csv"
OUT_CHART = "charts/q1_trends_python.png"

data = defaultdict(list)
with open(CLEAN_FILE, newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        data[r["geo"]].append((int(r["year"]), float(r["pct_internet_last_3m"])))

# Sort each country's series by year
for geo in data:
    data[geo].sort()

# Colorblind-safe Okabe-Ito palette
series = [
    ("NO", "Norway (100.0% in 2026)", "#0072B2", "-"),
    ("EU27_2020", "EU-27 (95.0% in 2026)", "#000000", "--"),
    ("IT", "Italy (94.4% in 2026)", "#D55E00", "-"),
    ("RO", "Romania (93.2% in 2026)", "#009E73", "-"),
]

plt.figure(figsize=(10, 6))
for code, label, color, ls in series:
    years = [p[0] for p in data[code]]
    vals = [p[1] for p in data[code]]
    plt.plot(years, vals, label=label, color=color, linestyle=ls, linewidth=2.5, marker="o", markersize=5)

plt.title("Italy nearly closed its internet-use gap with the EU-27 between 2015 and 2026", fontsize=13, fontweight="bold", pad=12)
plt.ylabel("% of individuals (last 3 months)")
plt.xlabel("Year")
plt.ylim(50, 103)
plt.xticks(range(2015, 2027))
plt.grid(axis="y", linestyle=":", alpha=0.6)
plt.legend(loc="lower right", frameon=True)
plt.figtext(0.01, 0.01, "Source: Eurostat (tin00028) | Licence: CC BY 4.0 compatible | Tool: Python (matplotlib)", fontsize=8, color="#555555")
plt.tight_layout(rect=[0, 0.03, 1, 1])
plt.savefig(OUT_CHART, dpi=150)
print(f"Saved chart to {OUT_CHART}")
