# Student Academic Performance Analysis Using Python, SQL and Power BI

**HCL Training Project – Data Analytics**

**Created by:** Mukul Kumar

## 1. About the Project

For this project, I worked on student academic data to understand how students perform in their studies. I wanted to find out how factors like study time, past failures and absences are related to final grades.

I used Python for cleaning and analysing the data, SQLite for database queries and Power BI to create the dashboard.

**Tools used:**
- Python (Pandas, Matplotlib)
- SQLite and SQL
- Power BI Desktop
- Excel/CSV

## 2. Project Progress

The following table shows the work completed during the project.

| Step | Work | Status |
|---|---|---|
| 1 | Project selection and definition | Complete |
| 2 | Project synopsis | Complete |
| 3 | SRS documentation | Complete |
| 4 | Dataset selection and data dictionary | Complete |
| 5 | GitHub repository setup | Complete |
| 6 | Data cleaning using Python | Complete |
| 7 | SQLite database and SQL queries | Complete |
| 8 | Data analysis and charts using Python | Complete |
| 9 | Power BI dashboard | Complete |
| 10 | Testing and README documentation | Complete |

## 3. Dataset Details

I used the Student Performance dataset from the UCI Machine Learning Repository.

- **Dataset:** Student Performance
- **File used:** `student-por.csv`
- **Records:** 649
- **Columns:** 33
- **Subject:** Portuguese
- **File format:** CSV (semicolon-separated)
- **Source:** https://archive.ics.uci.edu/dataset/320/student
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

**Dataset citation:**

Cortez, P. (2008). Student Performance [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T

The original dataset is stored in the `data/raw/` folder. I kept this file unchanged and performed the cleaning work on a separate copy.

## 4. Rules Used in the Analysis

I used the following rules to divide students into different performance categories.

| Category | Final Grade (G3) |
|---|---|
| Excellent | 16–20 |
| Very Good | 14–15 |
| Good | 12–13 |
| Sufficient | 10–11 |
| Fail | 0–9 |

Other rules:

- A student is considered passed when G3 is 10 or above.
- A student is considered low-performing when G3 is below 10.
- Absences are divided into four groups: 0, 1–5, 6–10 and 11 or more.

## 5. Results and Findings

After cleaning and analysing the dataset, I got the following results:

| KPI | Result |
|---|---:|
| Total Records | 649 |
| Average Final Grade (G3) | 11.91 |
| Pass Percentage | 84.59% |
| Low-Performing Records | 100 |
| Low-Performing Percentage | 15.41% |

### Some observations from the data

1. Students with no past class failures had an average final grade of 12.51, while students with one past failure had an average of 8.64.

2. Students who spend more time studying generally show better grades up to study-time level 3.

3. Students with 11 or more absences had a noticeably lower average grade of 10.65.

These results show relationships between different factors and student performance. They do not prove that one factor directly causes a change in grades.

## 6. Power BI Dashboard

I created the dashboard in Power BI Desktop using the file `dashboard/dashboard_data.csv`.

The dashboard contains:

**KPI Cards:**
- Total Records
- Average Final Grade
- Pass Percentage
- Low-Performing Count

**Charts:**
- Total records by performance category
- Average final grade by study time

**Filters (Slicers):**
- School
- Study Time

I also checked the dashboard values against the results calculated using Python and SQL.

### Dashboard Result Verification

| Check | Power BI | Python |
|---|---:|---:|
| Total Records | 649 | 649 |
| Average Final Grade | 11.91 | 11.91 |
| Pass Percentage | 84.59% | 84.59% |
| Low-Performing Records | 100 | 100 |
| Mousinho da Silveira – Records | 226 | 226 |
| Mousinho da Silveira – Average Grade | 10.65 | 10.65 |

The dashboard also shows changes in the results when the school filter is applied.

### Dashboard Screenshots

**Dashboard Overview**

![Dashboard overview](dashboard/screenshots/dashboard_overview.png)

**Dashboard with School Filter**

![Dashboard with school filter](dashboard/screenshots/dashboard_filtered_ms.png)

## 7. Project Folder Structure

The project files are arranged in the following folders:

```text
HCL-project/
│
├── data/
│   ├── raw/          Original dataset
│   ├── clean/        Cleaned dataset and quality log
│   └── student_performance.db
│
├── src/              Python scripts
│
├── sql/              SQL schema, views and queries
│
├── reports/          Charts, KPI results and analysis
│
├── dashboard/        Power BI file and dashboard data
│
├── tests/            Project test script
│
├── requirements.txt
└── README.md
```

## 8. How to Run the Project

To run the project, first open the project folder in VS Code or a terminal.

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

Run the Python files in the following order:

```bash
python src/clean_data.py

python src/build_database.py

python src/run_queries.py

python src/analysis.py

python src/export_dashboard_data.py

python tests/test_pipeline.py
```

### Work Done by Each File

| File | Purpose |
|---|---|
| `clean_data.py` | Cleans and checks the original dataset and saves the cleaned file. |
| `build_database.py` | Creates the SQLite database and stores the cleaned data. |
| `run_queries.py` | Runs the 11 SQL queries used in the analysis. |
| `analysis.py` | Calculates KPIs and creates 10 charts. |
| `export_dashboard_data.py` | Exports the data required for the Power BI dashboard. |
| `test_pipeline.py` | Runs 21 checks to test the project. |

**To open the dashboard:** Open `dashboard/HCL_Student_Dashboard.pbix` using Power BI Desktop on Windows.

## 9. Testing

I created a test script to check different parts of the project.

The test script includes 21 checks related to:
- Dataset and cleaned data
- SQL queries
- KPI calculations
- Generated charts

The tests help check whether the project outputs are being generated correctly.

## 10. Limitations

There are a few limitations in this project:

- The dataset does not contain student names or actual student IDs.
- `record_no` is only used as a row number for identification.
- I used only the Portuguese subject data, so subject-wise comparison is not included.
- The analysis shows relationships between factors and grades, not direct causes.
- This project does not predict future student grades.
- The grade scale used is 0–20, and the highest grade in the dataset is 19.
- The Power BI dashboard contains a limited number of KPIs, charts and filters.

## 11. Conclusion

Through this project, I got practical experience working with a real academic dataset. I used Python to clean and analyse the data, SQL to perform database queries and Power BI to present the results in dashboard form.

The analysis helped me understand how past failures, study time and absences are related to student performance.

This project also gave me an opportunity to practise the basic steps involved in a data analytics project, starting from collecting and cleaning data to analysing it and presenting the final results.
