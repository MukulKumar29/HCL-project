# Student Academic Performance Analysis Using Python, SQL and Power BI

HCL Training Project (Data Analytics)

**Author:** Mukul Kumar

## About the Project

This project analyses student academic data to find performance patterns, the link between absences and grades, and records that may need academic support.

**Workflow:** Python (cleaning and analysis) -> SQLite/SQL (queries) -> Power BI (dashboard)

## Project Status

| Step | Task | Status |
|---|---|---|
| 1 | Project selection and definition | Complete |
| 2 | Project synopsis | Complete |
| 3 | SRS documentation | Complete |
| 4 | Dataset selection and data dictionary | Complete |
| 5 | GitHub repository setup | Complete |
| 6 | Python data cleaning | Complete |
| 7 | SQLite database and SQL queries | Complete |
| 8 | Python analysis, KPIs and charts | Complete |
| 9 | Power BI dashboard | Complete |
| 10 | Testing and README | Complete |
## Dataset

- **Name:** Student Performance, UCI Machine Learning Repository
- **File used:** `student-por.csv` (Portuguese subject only), 649 rows, 33 columns, semicolon-separated
- **Source:** https://archive.ics.uci.edu/dataset/320/student
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Citation:** Cortez, P. (2008). Student Performance [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T
- **Original paper:** P. Cortez and A. Silva. Using Data Mining to Predict Secondary School Student Performance. FUBUTEC 2008, pp. 5-12, Porto, Portugal.

The original file is kept unchanged in `data/raw/`.

## Business Rules (approved)

| Item | Rule |
|---|---|
| Pass | Final grade G3 >= 10 |
| Low-performing record | G3 < 10 |
| Excellent / Very Good / Good / Sufficient / Fail | G3 16-20 / 14-15 / 12-13 / 10-11 / 0-9 |
| Absence bands (our grouping) | 0, 1-5, 6-10, 11+ |

## Key Results (calculated from the dataset)

| KPI | Value |
|---|---|
| Total records | 649 |
| Average final grade (G3) | 11.91 |
| Pass percentage | 84.59% |
| Low-performing records | 100 (15.41%) |

Main findings: records with past failures have much lower average final grades (0 failures: 12.51, 1 failure: 8.64); more weekly study time is associated with higher grades up to level 3; absences show a clear gap only at 11+ absences (average 10.65). Charts are in `reports/charts/` and the SQL outputs in `reports/sql_query_results.txt`. These are associations, not proof of cause.

## Power BI Dashboard

File: `dashboard/HCL_Student_Dashboard.pbix` (built with Power BI Desktop from `dashboard/dashboard_data.csv`).

The dashboard has 4 KPI cards (Total Records, Average Final Grade, Pass Percentage, Low-Performing Count), 2 charts (records by performance category, average final grade by study time) and 2 slicers (school, study time). The dashboard values were checked against the Python and SQL results.

| Check | Power BI | Python |
|---|---|---|
| Total records | 649 | 649 |
| Average final grade | 11.91 | 11.91 |
| Pass percentage | 84.59% | 84.59% |
| Low-performing records | 100 | 100 |
| Mousinho da Silveira filter: records / average grade | 226 / 10.65 | 226 / 10.65 |

![Dashboard overview](dashboard/screenshots/dashboard_overview.png)
![Dashboard with school filter](dashboard/screenshots/dashboard_filtered_ms.png)

## Folder Structure

```
HCL-project/
  data/raw/      original dataset (never edited)
  data/clean/    cleaned data and data quality log
  data/          SQLite database (student_performance.db)
  src/           Python scripts
  sql/           SQL schema, views and queries
  reports/       charts, KPI file, SQL and analysis outputs
  dashboard/     Power BI data, .pbix file and screenshots
  tests/         test script
```

## How to Run

Run all commands from the project root folder.

```
pip install -r requirements.txt
python src/clean_data.py
python src/build_database.py
python src/run_queries.py
python src/analysis.py
python src/export_dashboard_data.py
python tests/test_pipeline.py
```

| Script | What it does |
|---|---|
| `src/clean_data.py` | Validates the raw data, writes the clean CSV and `data_quality_log.csv` |
| `src/build_database.py` | Creates the SQLite database and loads the clean data |
| `src/run_queries.py` | Runs the 11 SQL queries in `sql/03_analysis_queries.sql` |
| `src/analysis.py` | Calculates KPIs, correlations and creates 10 charts |
| `src/export_dashboard_data.py` | Creates `dashboard/dashboard_data.csv` for Power BI |
| `tests/test_pipeline.py` | Runs 21 checks on data, SQL, KPIs and charts |

Power BI: open `dashboard/HCL_Student_Dashboard.pbix` in Power BI Desktop (Windows).

## Limitations

- The dataset has no student ID or name. `record_no` is only a technical row label.
- Only the Portuguese subject is used, so no comparison between subjects is made.
- Results show associations, not causes.
- This project does not predict future grades.
- The documented grade scale is 0-20, but the highest observed grade is 19.
- The dashboard is a compact version with 4 cards, 2 charts and 2 slicers.