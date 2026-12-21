# 📊 Internet Use Across Europe (2015–2026)

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Library-Matplotlib-11557c)
![Datawrapper](https://img.shields.io/badge/Tool-Datawrapper-18a1cd)
![Source](https://img.shields.io/badge/Source-Eurostat%20tin00028-003399)
![License](https://img.shields.io/badge/License-CC%20BY%204.0-green)

A reproducible data analysis and multi-tool visualization project exploring **Eurostat `tin00028`** (*Internet use by individuals — indicator `I_IU3`: last internet use in the last 3 months*) across Europe from **2015 to 2026**.

**Quick Navigation:** [Key Findings](#-key-findings) · [Visualizations](#-visualizations) · [Repository Structure](#-repository-structure) · [How to Reproduce](#-how-to-reproduce) · [Reports & Documentation](#-reports--documentation)

---

## 🔍 Key Findings

| Metric | 2015 | 2026 | Change |
| :--- | :---: | :---: | :---: |
| **Italy** | 65.57% | 94.44% | **+28.87 pp** |
| **EU-27 Average** | 77.75% | 95.00% | **+17.25 pp** |
| **Top Country (2026)** — Norway | — | **100.00%** | — |
| **Lowest Country (2026)** — Bulgaria | — | **88.43%** | — |

- **Closing the gap:** Italy rose nearly **29 percentage points** between 2015 and 2026, almost completely closing its gap with the EU-27 average.
- **Biggest gainers (2015 → 2026):** Türkiye (**+39.54 pp**), Romania (**+37.42 pp**), Bulgaria (**+31.77 pp**), Italy (**+28.87 pp**), and Serbia (**+26.46 pp**).
- **Data note:** Luxembourg shows a slight decline (`97.33% → 95.93%`, `-1.40 pp`). All Eurostat quality flags (`7` `b` break-in-series and `1` `e` estimated) are preserved in the cleaned dataset.

---

## 📈 Visualizations

### 1. Trend Over Time (2015–2026) — Python (`matplotlib`)
> Built with an Okabe-Ito colorblind-safe palette, distinct line styles (dashed for EU-27), and direct 2026 endpoint labels.

![Italy nearly closed its internet-use gap with the EU-27 between 2015 and 2026](charts/q1_trends_python.png)

### 2. Cross-Country Ranking (2026) — Datawrapper
> Sorted horizontal bar chart starting at `0` for an honest scale, with direct value labels and full country names.

![In 2026, regular internet use ranges from 100% in Norway to 88.4% in Bulgaria](charts/q2_2026_datawrapper.png)

---

## 🗂 Repository Structure

```text
data-visualization-project-2027/
├── raw-data/
│   └── tin00028_page_linear_2_0.csv      # Untouched raw Eurostat SDMX-CSV (v1, 427 × 21)
├── cleaned-data/
│   ├── tin00028_cleaned_v2.csv           # Cleaned dataset (v2, 427 × 5)
│   └── tin00028_2026_datawrapper.csv     # Filtered 2026 table for Datawrapper
├── scripts/
│   ├── clean_data.py                     # Data cleaning & inspection (v1 → v2)
│   ├── analyze_data.py                   # Exploratory analysis & 2015–2026 rankings
│   └── plot_trends.py                    # Generates Q1 Matplotlib chart
├── charts/
│   ├── q1_trends_python.png              # Tool 1: Python trend chart
│   └── q2_2026_datawrapper.png           # Tool 2: Datawrapper 2026 bar chart
├── exercises/
│   ├── exercise-1-learning-agreement.md
│   ├── exercise-4-cleaning-report.md
│   └── exercise-7-and-11-report.md
└── ai-conversations/                     # AI usage logs
```
## 🚀 How to Reproduce

```bash
# 1. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 2. Install dependencies
pip install matplotlib

# 3. Run the pipeline
python scripts/clean_data.py
python scripts/analyze_data.py
python scripts/plot_trends.py

## 📝 Reports & Documentation
```
- Exercise 1: [Learning Agreement](exercises/exercise-1-learning-agreement.md)
- Exercise 4: [Data Quality & Cleaning Report](exercises/exercise-4-cleaning-report.md)
- Exercises 7 & 11: [Tools Justification & Accessibility Check](exercises/exercise-7-and-11-report.md)

---
```

## 📜 Source & Licence
```
- **Dataset:** Eurostat (`tin00028`): *Internet use by individuals*
- **Licence:** CC BY 4.0 compatible
```  
