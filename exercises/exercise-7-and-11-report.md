# Exercises 7 & 11: Visualization Tools & Accessibility Check

- **Dataset:** Eurostat `tin00028` — Internet use by individuals (`I_IU3`: last internet use in last 3 months)
- **Date:** 21 December 2026

## Exercise 7: Two Visualization Tools Used

| Chart | Tool | File / Link | Why this tool was chosen |
| :--- | :--- | :--- | :--- |
| **Q1: Trend over time (2015–2026)** — Italy, EU-27, Norway, Romania | Python (`matplotlib`) | `charts/q1_trends_python.png` (`scripts/plot_trends.py`) | Fully reproducible code-based chart; easy control over Okabe-Ito palette, line styles, and exact annotations. |
| **Q2: Cross-country ranking (2026)** | Datawrapper | `charts/q2_2026_datawrapper.png` (`https://datawrapper.dwcdn.net/lh4LV/`) | Fast interactive horizontal bar chart with built-in sorting, clean typography, and integrated colorblind check. |

## Exercise 11: Accessibility Check

### Chart 1: Python Trend Line (`charts/q1_trends_python.png`)

![Italy nearly closed its internet-use gap with the EU-27 between 2015 and 2026](../charts/q1_trends_python.png)

- **Colorblind safety:** Uses the Okabe-Ito palette (`#0072B2`, `#000000`, `#D55E00`, `#009E73`), which stays distinguishable for protanopia, deuteranopia, and tritanopia.
- **Not color alone:** EU-27 uses a **dashed** line style (`--`) in addition to color, and the legend lists 2026 endpoints directly.
- **Readability & contrast:** High-contrast text on white background, clear finding-based title, labeled axes, and explicit source/licence footer.

### Chart 2: Datawrapper Bar Chart (`charts/q2_2026_datawrapper.png`)

![In 2026, regular internet use ranges from 100% in Norway to 88.4% in Bulgaria](../charts/q2_2026_datawrapper.png)

- **Honest scale:** Bar chart starts at `0` so bar lengths accurately reflect values.
- **Color & contrast:** Tested with Datawrapper's built-in colorblind check.
- **Labels:** Full country names (hiding `geo` code and `obs_flag` columns) with direct value labels.
