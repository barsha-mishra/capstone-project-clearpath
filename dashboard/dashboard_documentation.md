# Dashboard Documentation – ClearPath

**Live dashboard (Tableau Public):** [Open the ClearPath dashboard](https://public.tableau.com/app/profile/barsha.mishra1113/viz/ClearPathDashboard/ClearPathProblemOverview)
**Workbook file:** `clearpath_dashboard.twbx`

## Purpose
This dashboard shows Chleo (CEO) **why people in Germany need clear, trustworthy guidance** – and where ClearPath can help her company most. It focuses on the communication layer: clear insights, not technical statistics.

## Screenshots
![Overview](screenshot_1_overview.png)
![Problem map](screenshot_2_problem_map.png)
![Residents and client questions](screenshot_3_residents_and_questions.png)

## The 7 metrics

| # | Metric | Why Chleo cares | Data source | Data type |
|---|---|---|---|---|
| 1 | **39%** of citizens find dealing with authorities complicated | Shows the problem is big and real | Destatis – Lebenslagenbefragung 2023 (report) | Real |
| 2 | **Hardest life situations** (bar chart) – court case (0.5), divorce (0.6), tax return, unemployment, financial problems, old-age poverty (0.8) | Shows *when* people need help most | Destatis – Lebenslagenbefragung 2023, Table 1 (`life_events_satisfaction_2023.csv`) | Real |
| 3 | **Where people struggle most** (bar chart) – understanding the law (0.5), online services (0.6), opening hours and waiting time (0.7) | Shows *what* people struggle with – exactly what ClearPath solves | Destatis – Lebenslagenbefragung 2023, Table 1, official averages (`factor_averages_2023.csv`) | Real |
| 4 | **Problem map** (heatmap: 23 life situations × 17 factors) | One picture of all pain points; orange = below average | `life_events_satisfaction_2023.csv` | Real |
| 5 | **Foreign residents 2018–2025** – from 10.9M to 14.1M | Shows a large, growing user group that may face a language barrier | Destatis – Central Register of Foreigners (`foreign_population_by_citizenship_2018_2025.csv`) | Real |
| 6 | **Largest citizenship groups (2025)** – Turkey, Ukraine, Syria, Romania, Poland… | Shows which languages matter most for the app | Same as metric 5 | Real |
| 7 | **Client questions by topic** – routine vs. needs a consultant | Shows how much consultant time ClearPath could free up | `synthetic_enquiries_2026.csv` | **SYNTHETIC** |

## How to read the scores
Citizens rated their experience with authorities from **–2 (very unhappy)** to **+2 (very happy)**. The average is **1.0**. Anything below 1.0 means people are less happy than usual – shown in **orange** on the problem map.

## How to navigate
- The dashboard is one page – scroll from top to bottom.
- **Top:** the key message (39%) and how to read the scores.
- **Middle:** where and when people struggle (metrics 2–4).
- **Bottom:** who the users are (metrics 5–6) and the business case for Chleo's company (metric 7).
- Hover over any bar or square to see the exact value.

## Data notes (honesty)
- All real values were checked by hand against the original Destatis sources.
- Metric 3 uses the **official averages** from the report (Destatis weights its averages), not a simple average calculated in Tableau – so the numbers match the report exactly.
- Grey/empty squares in the problem map = too few survey answers ("/" in the report). No values were invented.
- Destatis rounds foreign population numbers to multiples of 5 for privacy.
- The 2023 survey is the latest published edition (no 2025 edition was available in November 2026).
- **Metric 7 is synthetic example data**, created for this project. It does not show real company results; the numbers (e.g. share of routine questions) are assumptions to be checked in a pilot.