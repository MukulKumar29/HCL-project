"""
build_database.py - Step 7: create the SQLite database and load the cleaned data.
Run from the project root:   python src/build_database.py
Reads : data/clean/student_por_clean.csv, sql/01_schema.sql, sql/02_views.sql
Writes: data/student_performance.db
"""
import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "clean" / "student_por_clean.csv"
DB = ROOT / "data" / "student_performance.db"

df = pd.read_csv(CSV)
con = sqlite3.connect(DB)
con.executescript((ROOT / "sql" / "01_schema.sql").read_text())
df.to_sql("students", con, if_exists="append", index=False)
con.executescript((ROOT / "sql" / "02_views.sql").read_text())
con.commit()

rows = con.execute("SELECT COUNT(*) FROM students").fetchone()[0]
print(f"Database created: {DB.relative_to(ROOT)}")
print(f"Rows loaded into students: {rows} (CSV rows: {len(df)})")
assert rows == len(df) == 649, "Row count mismatch"
con.close()
