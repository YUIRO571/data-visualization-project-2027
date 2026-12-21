# Data Visualization Project 2027

Individual project work for Data Visualization (Master's in Data Science, University of Milano-Bicocca).

## Repository Structure
- `raw-data/` — untouched original datasets (or download steps)
- `cleaned-data/` — versioned cleaned datasets (`v1`, `v2`, ...)
- `exercises/` — mandatory and optional exercise reports (starting with Exercise 1)
- `charts/` — paper sketches, tool test outputs, and final charts
- `ai-conversations/` — logs/exports of AI conversations declared in Appendix A

cat << 'EOF' > README.md
# Data Visualization 2027 — Eurostat `tin00028`

Reproducible data analysis and multi-tool visualization project examining **Internet use by individuals** (`I_IU3`: last internet use in the last 3 months) across Europe from 2015 to 2026.

## Key Findings
- **Italy vs. EU-27 (2015 → 2026):** Italy rose from **65.57%** to **94.44%** (**+28.87 pp**), nearly closing the gap with the EU-27 average (**77.75% → 95.0%**, **+17.25 pp**).
- **Biggest gainers (2015 → 2026):** Türkiye (+39.54 pp), Romania (+37.42 pp), Bulgaria (+31.77 pp), Italy (+28.87 pp), and Serbia (+26.46 pp).
- **2026 snapshot:** Ranges from **100.0%** in Norway to **88.43%** in Bulgaria.
- **Data note:** Luxembourg shows a slight decline (97.33% → 95.93%, -1.40 pp); 7 `b` (break in series) and 1 `e` (estimated) Eurostat flags are preserved in the cleaned dataset.

## Repository Structure
- `raw-data/tin00028_page_linear_2_0.csv` — Untouched raw Eurostat SDMX-CSV (`v1`, 427 rows × 21 cols).
- `cleaned-data/tin00028_cleaned_v2.csv` — Cleaned dataset (`v2`, 427 rows × 5 cols).
- `cleaned-data/tin00028_2026_datawrapper.csv` — Filtered 2026 table used for Datawrapper.
- `scripts/clean_data.py` — Reproducible cleaning and inspection script (`v1 → v2`).
- `scripts/analyze_data.py` — Exploratory analysis script for rankings and 2015–2026 changes.
- `scripts/plot_trends.py` — Generates the Python (`matplotlib`) trend chart.
- `charts/q1_trends_python.png` — Tool 1: Multi-line trend chart (Okabe-Ito palette).
- `charts/q2_2026_datawrapper.png` — Tool 2: Datawrapper horizontal bar chart for 2026.
- `exercises/exercise-1-learning-agreement.md` — Learning agreement.
- `exercises/exercise-4-cleaning-report.md` — Quality assessment, cleaning log, and data limits.
- `exercises/exercise-7-and-11-report.md` — Visualization tools justification and accessibility checks.
- `ai-conversations/` — AI usage logs.

## How to Reproduce
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install matplotlib
python scripts/clean_data.py
python scripts/analyze_data.py
python scripts/plot_trends.py
```

## Source & Licence
Source: Eurostat (tin00028) : Internet use by individuals

Licence: CC BY 4.0 compatible