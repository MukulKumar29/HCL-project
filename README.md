# Student Academic Performance Analysis Using Python, SQL and Power BI

HCL Training Project (Data Analytics)

**Author:** Mukul Kumar

## About the Project

This project analyses student academic data to find performance patterns, the link between absences and grades, and records that may need academic support. The workflow is:

**Python (cleaning and analysis) -> SQLite/SQL (queries) -> Power BI (dashboard)**

## Project Status

| Step | Task | Status |
|---|---|---|
| 1 | Project selection and definition | Complete |
| 2 | Project synopsis | Complete |
| 3 | SRS documentation | Complete |
| 4 | Dataset selection and data dictionary | Complete |
| 5 | GitHub repository setup | In progress |
| 6 | Python data cleaning | Pending |
| 7 | SQLite database and SQL queries | Pending |
| 8 | Python analysis, KPIs and charts | Pending |
| 9 | Power BI dashboard | Pending |
| 10 | Testing, final report and viva preparation | Pending |

## Dataset

- **Name:** Student Performance (UCI Machine Learning Repository)
- **File used:** `student-por.csv` (Portuguese subject records only)
- **Size:** 649 rows, 33 columns
- **Delimiter:** semicolon (`;`)
- **Source:** https://archive.ics.uci.edu/dataset/320/student
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

**Citation:**
Cortez, P. (2008). Student Performance [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T

Original paper: P. Cortez and A. Silva. Using Data Mining to Predict Secondary School Student Performance. Proceedings of the 5th Future Business Technology Conference (FUBUTEC 2008), pp. 5-12, Porto, Portugal, 2008.

The original file is kept unchanged in `data/raw/`.

## Tools Used

| Tool | Purpose |
|---|---|
| Python and Pandas | Data cleaning and analysis |
| Matplotlib | Charts |
| SQLite and SQL | Database and analytical queries |
| Power BI | Interactive dashboard |
| Excel | Dataset inspection and validation |
| GitHub | Version control |

## Folder Structure

```
HCL-project/
  data/raw/      original dataset (never edited)
  data/clean/    cleaned data and data quality log
  src/           Python scripts
  sql/           SQL scripts
  reports/       charts and analysis outputs
  dashboard/     Power BI file and screenshots
  docs/          project documentation
  tests/         test scripts and test records
```

## Important Limitations

- The dataset has no student ID or name. Any record number created in this project is only a technical label, not an original student ID.
- Only the Portuguese subject is used, so no comparison between subjects is made.
- Results show associations, not causes.
- This project does not predict future grades.

## How to Run

Instructions will be added as each step is completed.