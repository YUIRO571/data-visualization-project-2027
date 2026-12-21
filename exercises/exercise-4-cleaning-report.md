# Exercise 4: Quality Assessment and Cleaning Report

- **Dataset:** Eurostat `tin00028` — Internet use by individuals (`I_IU3`: last internet use in last 3 months)
- **Raw file:** `raw-data/tin00028_page_linear_2_0.csv` (untouched, `v1`)
- **Cleaned file:** `cleaned-data/tin00028_cleaned_v2.csv` (`v2`)
- **Script:** `scripts/clean_data.py`
- **Date:** 21 December 2026

## 1. Cleaning plan (before changing anything)
| Problem | Task (checklist item) | Priority |
| :--- | :--- | :--- |
| 21 SDMX-CSV columns contain redundant code/label pairs and empty metadata (`CONF_STATUS`). | Remove unnecessary columns | High |
| Verbose Eurostat headers (`Geopolitical entity (reporting)`, `OBS_VALUE`). | Standardise column names | Medium |
| `TIME_PERIOD` and `OBS_VALUE` stored as text in CSV. | Convert data types (`year` → int, value → float) | High |
| 8 rows carry Eurostat flags (`b`: break in series, 7 rows; `e`: estimated, 1 row). | Preserve flags without losing information | High |
| Check for duplicates on `(geo, TIME_PERIOD, indic_is)`. | Check and remove duplicates (last) | Low |

## 2. Cleaning log
| Step | What changed | Rows or cells affected | File version |
| :--- | :--- | :--- | :--- |
| 1 | Kept raw Eurostat file untouched in `raw-data/`. | 427 rows, 21 cols | `v1` |
| 2 | Selected 5 columns (`geo`, `country`, `year`, `pct_internet_last_3m`, `obs_flag`); dropped 16 redundant/empty columns. | 427 rows (21 → 5 cols) | `v1 → v2` |
| 3 | Renamed columns, stripped whitespace, cast `year` to int and value to float, kept `obs_flag`. | 427 rows | `v1 → v2` |
| 4 | Checked duplicates on `(geo, year)` — 0 found, 0 removed. | 0 rows | `v2` (final) |

## 3. Before and after
- **Before (`v1`):** 427 rows, 21 columns, 0 missing `OBS_VALUE`, 7 `b` flags, 1 `e` flag, 0 duplicates.
- **After (`v2`):** 427 rows, 5 columns, 0 missing values, 7 `b` flags, 1 `e` flag, 0 duplicates.

## 4. Limits of your data
- **Implicitly missing country-years:** 39 entities × 12 years (2015–2026) = 468 possible pairs, but only 427 rows exist (41 country-year observations are omitted in the source).
- **Flags:** 7 `b` (break in time series) and 1 `e` (estimated) rows are preserved in `obs_flag` and will be noted on any chart showing them.
- **No imputation:** All values are Eurostat's published figures; none were estimated or filled.
