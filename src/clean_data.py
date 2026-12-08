"""
clean_data.py  -  Step 6: Data validation and cleaning

Reads  : data/raw/student-por.csv   (original file, never modified)
Writes : data/clean/student_por_clean.csv
         data/clean/data_quality_log.csv

Run from the project root folder:   python src/clean_data.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "student-por.csv"
CLEAN = ROOT / "data" / "clean" / "student_por_clean.csv"
LOG = ROOT / "data" / "clean" / "data_quality_log.csv"

# ---- Expected values, taken from student.txt ----
CATEGORIES = {
    "school": {"GP", "MS"}, "sex": {"F", "M"}, "address": {"U", "R"},
    "famsize": {"LE3", "GT3"}, "Pstatus": {"T", "A"},
    "Mjob": {"teacher", "health", "services", "at_home", "other"},
    "Fjob": {"teacher", "health", "services", "at_home", "other"},
    "reason": {"home", "reputation", "course", "other"},
    "guardian": {"mother", "father", "other"},
    "schoolsup": {"yes", "no"}, "famsup": {"yes", "no"}, "paid": {"yes", "no"},
    "activities": {"yes", "no"}, "nursery": {"yes", "no"},
    "higher": {"yes", "no"}, "internet": {"yes", "no"}, "romantic": {"yes", "no"},
}
# (minimum, maximum) allowed values
RANGES = {
    "age": (15, 22), "Medu": (0, 4), "Fedu": (0, 4),
    "traveltime": (1, 4), "studytime": (1, 4), "failures": (0, 3),
    "famrel": (1, 5), "freetime": (1, 5), "goout": (1, 5),
    "Dalc": (1, 5), "Walc": (1, 5), "health": (1, 5),
    "absences": (0, 93), "G1": (0, 20), "G2": (0, 20), "G3": (0, 20),
}

log = []
def add(check, column, expected, result, status, action):
    log.append({"check_no": len(log) + 1, "check": check, "column": column,
                "expected": expected, "result": result, "status": status,
                "action": action})

# 1. Load (semicolon delimiter)
df = pd.read_csv(RAW, sep=";")
print("Loaded:", df.shape)
add("Row count", "all", "649 rows", f"{len(df)} rows",
    "PASS" if len(df) == 649 else "FAIL", "None")
add("Column count", "all", "33 columns", f"{df.shape[1]} columns",
    "PASS" if df.shape[1] == 33 else "FAIL", "None")

# 2. Missing values and duplicates
missing = int(df.isna().sum().sum())
add("Missing values", "all", "0", str(missing),
    "PASS" if missing == 0 else "ISSUE", "None needed" if missing == 0 else "Review")
dups = int(df.duplicated().sum())
add("Exact duplicate rows", "all", "0", str(dups),
    "PASS" if dups == 0 else "ISSUE", "None needed" if dups == 0 else "Review")

# 3. Whitespace / spelling in text columns
text_cols = df.select_dtypes(exclude="number").columns
for c in text_cols:
    n = int((df[c] != df[c].str.strip()).sum())
    add("Leading/trailing spaces", c, "0 values", f"{n} values",
        "PASS" if n == 0 else "FIXED", "None needed" if n == 0 else "Trimmed")
    df[c] = df[c].str.strip()

# 4. Allowed categories
for c, allowed in CATEGORIES.items():
    bad = sorted(set(df[c].unique()) - allowed)
    add("Valid category codes", c, ", ".join(sorted(allowed)),
        "all valid" if not bad else f"invalid: {bad}",
        "PASS" if not bad else "ISSUE", "None needed" if not bad else "Review")

# 5. Numeric ranges
for c, (lo, hi) in RANGES.items():
    omin, omax = int(df[c].min()), int(df[c].max())
    ok = lo <= omin and omax <= hi
    add("Numeric range", c, f"{lo} to {hi}", f"observed {omin} to {omax}",
        "PASS" if ok else "ISSUE", "None needed" if ok else "Review")

# 6. Documented notes (not errors)
add("Documentation note", "G1, G2, G3", "Documented scale 0-20",
    "Observed maximum is 19 in this file", "NOTE",
    "Reported as two separate facts; no change")
add("Documentation note", "absences", "student.txt documents 0 to 93",
    f"Observed 0 to {int(df['absences'].max())}", "NOTE",
    "Reported as two separate facts; no change")
add("Documentation note", "failures",
    "student.txt text: 'n if 1<=n<3, else 4' (unclear)",
    f"Observed values {sorted(df['failures'].unique().tolist())}", "NOTE",
    "Used as the coded past-failure count exactly as supplied")

# 7. Record number (the dataset has no student ID)
df.insert(0, "record_no", range(1, len(df) + 1))
add("Record number added", "record_no", "Unique label 1..N",
    f"1..{len(df)}, unique={df['record_no'].is_unique}", "ADDED",
    "Technical row label only. NOT an original student ID")

# 8. Rows removed
add("Rows removed", "all", "Only genuinely invalid rows", "0 rows removed",
    "PASS", "No valid records were deleted")

# Save
CLEAN.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(CLEAN, index=False)
pd.DataFrame(log).to_csv(LOG, index=False)

counts = pd.DataFrame(log)["status"].value_counts().to_dict()
print("Clean file :", CLEAN.relative_to(ROOT), df.shape)
print("Quality log:", LOG.relative_to(ROOT), f"({len(log)} checks)")
print("Status summary:", counts)
