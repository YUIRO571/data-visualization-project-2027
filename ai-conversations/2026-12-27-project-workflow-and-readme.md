# AI Conversation Log — Data Visualization Project (Eurostat `tin00028`)

- **Date:** 21–27 December 2026
- **Tool:** Gemini, Claude (claude just to plan the project, brainstorming the ideas on what to build and what not to)
- **Repository:** `YUIRO571/data-visualization-project-2027`
- **Purpose:** Structured documentation of AI assistance used for reporting, visualization review, accessibility checks, and GitHub repository presentation.

---

## 1. Scope of AI Usage

AI was used as a **technical assistant and editor** for documentation, formatting, and workflow verification—not to replace independent data analysis or critical judgment. All code execution, file management, visual inspection, and final verification were performed locally in VS Code and directly on GitHub.

| Project Phase | How AI Was Used | Human Action / Verification |
| :--- | :--- | :--- |
| **Exercise 7 & 11 Report** | Drafted the structured Markdown report comparing Python (`matplotlib`) and Datawrapper, plus a checklist of accessibility properties. | Reviewed wording against the actual generated charts (`charts/q1_trends_python.png` and `charts/q2_2026_datawrapper.png`), verified metrics, and committed `exercises/exercise-7-and-11-report.md`. |
| **Inline Chart Embedding** | Provided relative Markdown image paths (`../charts/...`) so both charts render properly inside the `exercises/` subfolder. | Replaced file paths, saved locally, pushed to GitHub, and visually confirmed both charts loaded inline. |
| **README Redesign** | Proposed a clearer layout with Shields.io badges, quick-navigation links, a key findings summary table, a directory tree, and reproduction commands. | Customized sections to fit the repository scope and updated `README.md` directly. |
| **Markdown & Git Debugging** | Identified and resolved formatting issues (unclosed triple backticks breaking the *Source & Licence* block, duplicated template header with `cat << 'EOF'`, and bash code fence rendering). | Fixed line-by-line in VS Code, verified unsaved changes (`Cmd + S`), staged/committed/pushed via terminal, and inspected the live rendered page on GitHub. |

---

## 2. Representative Prompts & Outcomes

*Note: Casual phrasing has been condensed into concise summaries representing the core requests.*

1. **Structuring the Exercise 7 & 11 Report**
   - **Prompt intent:** Create a concise report explaining the choice of two visualization tools (`matplotlib` for the 2015–2026 trend line and Datawrapper for the 2026 cross-country bar chart) and documenting accessibility checks.
   - **AI output:** Markdown table comparing tool justifications and bulleted accessibility review covering colorblind-safe palette (Okabe-Ito), redundant line encoding (dashed EU-27 line), zero-baseline integrity, contrast, and direct labeling.
   - **Verification:** Confirmed all hex codes, file names, and chart attributes matched `scripts/plot_trends.py` and the Datawrapper export.

2. **Embedding Visualizations in Markdown**
   - **Prompt intent:** Embed the two final PNG charts directly underneath their respective accessibility statements in `exercises/exercise-7-and-11-report.md`.
   - **AI output:** Corrected relative paths (`../charts/q1_trends_python.png` and `../charts/q2_2026_datawrapper.png`) with descriptive alt text matching chart titles.
   - **Verification:** Pushed to `main` and checked GitHub rendering to confirm neither image returned a broken link.

3. **Polishing & Troubleshooting `README.md`**
   - **Prompt intent:** Upgrade a plain-text README into a user-friendly, scannable landing page and fix GitHub rendering bugs (misformatted code blocks and stray headers).
   - **AI output:** Complete README template with badges, navigation bar, findings table, repository tree, reproduction steps, report links, and Eurostat attribution. Diagnosed unclosed triple backticks and missing code fences around bash comments.
   - **Verification:** Cleaned up duplicate header lines, saved locally, pushed commits, and refreshed the live GitHub repository to inspect the final layout.

---

## 3. Reflection on Limitations & AI Reliability

- **No direct live-repo access:** AI could not directly browse the live GitHub URL to verify rendered output, so visual inspection had to be performed manually via screenshots and browser refreshes.
- **Formatting edge cases:** Nested triple backticks in chat responses caused copy-paste splits in the *How to Reproduce* section, requiring manual adjustment to keep a single clean `bash` block.
- **Accountability:** All Eurostat figures (`tin00028`, `I_IU3`, 2015–2026), quality flags (`7` `b` and `1` `e`), and repository contents remain the author's responsibility and were verified against the local CSVs and Python scripts.
