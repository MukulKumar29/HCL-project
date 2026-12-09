"""
export_dashboard_data.py - Step 9: create the table that Power BI will import.
Run from the project root:   python src/export_dashboard_data.py
Reads : data/student_performance.db (view v_student_performance)
Writes: dashboard/dashboard_data.csv
Adds label and sort-order columns so Power BI shows categories in the right order.
"""
import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
con = sqlite3.connect(ROOT / "data" / "student_performance.db")
df = pd.read_sql_query("SELECT * FROM v_student_performance", con)
con.close()

df["studytime_label"] = df.studytime.map({1: "<2 hours", 2: "2-5 hours", 3: "5-10 hours", 4: ">10 hours"})
df["category_order"] = df.performance_category.map(
    {"Fail": 1, "Sufficient": 2, "Good": 3, "Very Good": 4, "Excellent": 5})
df["absence_band_order"] = df.absence_band.map({"0": 1, "1-5": 2, "6-10": 3, "11+": 4})
df["school_name"] = df.school.map({"GP": "Gabriel Pereira", "MS": "Mousinho da Silveira"})
df["sex_label"] = df.sex.map({"F": "Female", "M": "Male"})

out = ROOT / "dashboard" / "dashboard_data.csv"
df.to_csv(out, index=False)
print("Saved", out.relative_to(ROOT), df.shape)
print("Pass %:", round(100 * (df.pass_status == "Pass").mean(), 2), "| Low-performing:", int(df.low_performing.sum()))