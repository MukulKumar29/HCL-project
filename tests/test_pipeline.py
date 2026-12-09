"""
test_pipeline.py - Step 10: simple checks that the whole pipeline is correct.
Run from the project root:   python tests/test_pipeline.py
No extra library is needed. Each check prints PASS or FAIL.
"""
import sqlite3
import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
raw = pd.read_csv(ROOT / "data" / "raw" / "student-por.csv", sep=";")
clean = pd.read_csv(ROOT / "data" / "clean" / "student_por_clean.csv")
dash = pd.read_csv(ROOT / "dashboard" / "dashboard_data.csv")
con = sqlite3.connect(ROOT / "data" / "student_performance.db")
results = []

def check(name, condition):
    results.append(bool(condition))
    print(("PASS  " if condition else "FAIL  ") + name)

def sql(q):
    return con.execute(q).fetchone()[0]

# ---- Raw and clean data ----
check("T1  Raw file has 649 rows and 33 columns", raw.shape == (649, 33))
check("T2  Raw file has no missing values", raw.isna().sum().sum() == 0)
check("T3  Raw file has no duplicate rows", raw.duplicated().sum() == 0)
check("T4  Clean file has 649 rows and 34 columns (33 + record_no)", clean.shape == (649, 34))
check("T5  Clean values equal raw values (no data changed)", raw.equals(clean.drop(columns="record_no")))
check("T6  record_no is unique", clean.record_no.is_unique)
check("T7  All grades G1, G2, G3 are within 0-20", clean[["G1", "G2", "G3"]].stack().between(0, 20).all())

# ---- Database and SQL ----
check("T8  Database table has 649 rows", sql("SELECT COUNT(*) FROM students") == 649)
check("T9  SQL average G3 equals pandas average G3",
      abs(sql("SELECT AVG(G3) FROM students") - clean.G3.mean()) < 1e-9)
check("T10 SQL pass count equals pandas pass count (G3 >= 10)",
      sql("SELECT COUNT(*) FROM v_student_performance WHERE pass_status='Pass'") == (clean.G3 >= 10).sum())
check("T11 SQL low-performing count equals pandas count (G3 < 10)",
      sql("SELECT SUM(low_performing) FROM v_student_performance") == (clean.G3 < 10).sum())
check("T12 Performance categories add up to 649",
      sql("SELECT COUNT(performance_category) FROM v_student_performance") == 649)
check("T13 Category boundaries are correct",
      sql("SELECT COUNT(*) FROM v_student_performance WHERE (G3>=16 AND performance_category!='Excellent') "
          "OR (G3 IN (14,15) AND performance_category!='Very Good') OR (G3 IN (12,13) AND performance_category!='Good') "
          "OR (G3 IN (10,11) AND performance_category!='Sufficient') OR (G3<10 AND performance_category!='Fail')") == 0)
try:
    con.execute("INSERT INTO students (record_no,school,sex,age,address,famsize,Pstatus,Medu,Fedu,Mjob,Fjob,reason,"
                "guardian,traveltime,studytime,failures,schoolsup,famsup,paid,activities,nursery,higher,internet,"
                "romantic,famrel,freetime,goout,Dalc,Walc,health,absences,G1,G2,G3) VALUES "
                "(9999,'GP','F',16,'U','GT3','T',1,1,'other','other','home','mother',1,1,0,'no','no','no','no','no',"
                "'yes','yes','no',3,3,3,1,1,3,0,10,10,25)")
    inserted = True
except sqlite3.IntegrityError:
    inserted = False
con.rollback()
check("T14 Invalid grade G3=25 is rejected by the database", inserted is False)

# ---- KPIs ----
kpi = pd.read_csv(ROOT / "reports" / "kpi_summary.csv").set_index("kpi")["value"]
check("T15 KPI total records = 649", int(kpi["Total records"]) == 649)
check("T16 KPI average G3 = 11.91", round(float(kpi["Average final grade (G3)"]), 2) == 11.91)
check("T17 KPI pass percentage = 84.59", round(float(kpi["Pass percentage"]), 2) == 84.59)
check("T18 KPI low-performing count = 100", int(kpi["Low-performing records (G3 < 10)"]) == 100)

# ---- Dashboard data and charts ----
check("T19 Dashboard data has 649 rows", len(dash) == 649)
check("T20 Dashboard pass % equals KPI pass %", round(100 * (dash.pass_status == "Pass").mean(), 2) == 84.59)
check("T21 10 chart images exist", len(list((ROOT / "reports" / "charts").glob("*.png"))) == 10)

con.close()
print(f"\n{sum(results)} of {len(results)} checks passed")
sys.exit(0 if all(results) else 1)