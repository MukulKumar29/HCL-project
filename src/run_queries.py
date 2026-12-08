"""
run_queries.py - Step 7: run every query in sql/03_analysis_queries.sql,
print the results and save them to reports/sql_query_results.txt.
Run from the project root:   python src/run_queries.py
"""
import re
import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "student_performance.db"
SQL_FILE = ROOT / "sql" / "03_analysis_queries.sql"
OUT = ROOT / "reports" / "sql_query_results.txt"

text = SQL_FILE.read_text()
blocks = re.split(r"^-- name:\s*", text, flags=re.M)[1:]
con = sqlite3.connect(DB)
report = []
for block in blocks:
    title, _, query = block.partition("\n")
    result = pd.read_sql_query(query.strip(), con)
    section = f"{title.strip()}\n{result.to_string(index=False)}\n"
    print(section)
    report.append(section)
con.close()

OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(report))
print(f"Saved: {OUT.relative_to(ROOT)}  ({len(blocks)} queries)")
