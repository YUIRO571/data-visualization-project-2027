import csv
from collections import defaultdict

CLEAN_FILE = "cleaned-data/tin00028_cleaned_v2.csv"

with open(CLEAN_FILE, newline="", encoding="utf-8") as f:
    rows = [
        {
            "geo": r["geo"],
            "country": r["country"],
            "year": int(r["year"]),
            "val": float(r["pct_internet_last_3m"]),
            "flag": r["obs_flag"],
        }
        for r in csv.DictReader(f)
    ]

years = sorted({r["year"] for r in rows})
min_year, max_year = years[0], years[-1]

# Check what aggregate codes exist (e.g. EU27_2020, EA20, etc.)
geos = sorted({(r["geo"], r["country"]) for r in rows})
aggregates = [g for g in geos if g[0].startswith(("EU", "EA")) or len(g[0]) > 2]
print("=== POSSIBLE AGGREGATES ===")
for code, name in aggregates:
    print(f"  {code}: {name}")

# Group by year
by_year = defaultdict(list)
for r in rows:
    by_year[r["year"]].append(r)

# Exclude aggregates for country rankings
agg_codes = {g[0] for g in aggregates}
def countries_only(year_rows):
    return [r for r in year_rows if r["geo"] not in agg_codes]

print(f"\n=== LATEST YEAR WITH DATA: {max_year} ===")
latest = sorted(countries_only(by_year[max_year]), key=lambda x: x["val"], reverse=True)
print("Top 5 countries:")
for r in latest[:5]:
    print(f"  {r['geo']} ({r['country']}): {r['val']}% {r['flag']}")
print("Bottom 5 countries:")
for r in latest[-5:]:
    print(f"  {r['geo']} ({r['country']}): {r['val']}% {r['flag']}")

# Check Italy & aggregates in min_year and max_year
print(f"\n=== ITALY & AGGREGATES ({min_year} vs {max_year}) ===")
for target in ["IT"] + [g[0] for g in aggregates]:
    vals = sorted([r for r in rows if r["geo"] == target], key=lambda x: x["year"])
    if vals:
        first, last = vals[0], vals[-1]
        diff = round(last["val"] - first["val"], 2)
        print(f"  {target} ({last['country']}): {first['year']}={first['val']}% -> {last['year']}={last['val']}% (change: +{diff} pp)")

# Biggest gainers (min_year -> max_year)
first_map = {r["geo"]: r for r in countries_only(by_year[min_year])}
last_map = {r["geo"]: r for r in countries_only(by_year[max_year])}
changes = []
for geo in sorted(set(first_map) & set(last_map)):
    diff = round(last_map[geo]["val"] - first_map[geo]["val"], 2)
    changes.append((diff, geo, last_map[geo]["country"], first_map[geo]["val"], last_map[geo]["val"]))

changes.sort(reverse=True)
print(f"\n=== BIGGEST GAINERS ({min_year} -> {max_year}) ===")
for diff, geo, name, v1, v2 in changes[:5]:
    print(f"  {geo} ({name}): {v1}% -> {v2}% (+{diff} pp)")

print(f"\n=== SMALLEST GAINERS ({min_year} -> {max_year}) ===")
for diff, geo, name, v1, v2 in changes[-5:]:
    print(f"  {geo} ({name}): {v1}% -> {v2}% ({diff:+.2f} pp)")
