import csv
from collections import Counter

RAW_FILE = "raw-data/tin00028_page_linear_2_0.csv"
CLEAN_FILE = "cleaned-data/tin00028_cleaned_v2.csv"

with open(RAW_FILE, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print("=== RAW DATA INSPECTION ===")
print("Total rows:", len(rows))
print("Columns:", len(rows[0]))
print("Unique entities (geo):", len({r["geo"] for r in rows}))
print("Years:", sorted({r["TIME_PERIOD"] for r in rows}))
print("Missing OBS_VALUE:", sum(1 for r in rows if r["OBS_VALUE"].strip() == ""))
print("OBS_FLAG counts:", Counter(r["OBS_FLAG"] for r in rows if r["OBS_FLAG"].strip() != ""))

print("\n=== FLAGGED ROWS (b = break in series, e = estimated) ===")
for r in rows:
    if r["OBS_FLAG"].strip() != "":
        print(r["geo"], r["Geopolitical entity (reporting)"], r["TIME_PERIOD"], r["OBS_VALUE"], r["OBS_FLAG"])

# Check duplicates on (geo, TIME_PERIOD, indic_is)
dups = len(rows) - len({(r["geo"], r["TIME_PERIOD"], r["indic_is"]) for r in rows})
print("\nDuplicate (geo, year, indicator) rows:", dups)

# Write cleaned dataset (v2) keeping OBS_FLAG intact
out_cols = ["geo", "country", "year", "pct_internet_last_3m", "obs_flag"]
with open(CLEAN_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=out_cols)
    writer.writeheader()
    for r in rows:
        writer.writerow({
            "geo": r["geo"].strip(),
            "country": r["Geopolitical entity (reporting)"].strip(),
            "year": int(r["TIME_PERIOD"]),
            "pct_internet_last_3m": float(r["OBS_VALUE"]),
            "obs_flag": r["OBS_FLAG"].strip(),
        })

print(f"\nSaved {CLEAN_FILE} with {len(rows)} rows and {len(out_cols)} columns.")
