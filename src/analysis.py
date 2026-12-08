"""
analysis.py - Step 8: KPIs, tables and charts using Pandas and Matplotlib.
Run from the project root:   python src/analysis.py
Reads : data/student_performance.db  (view v_student_performance, built in Step 7)
Writes: reports/kpi_summary.csv, reports/analysis_tables.txt, reports/charts/*.png
Rules (approved): Pass = G3 >= 10 | categories: Excellent 16-20, Very Good 14-15,
Good 12-13, Sufficient 10-11, Fail 0-9 | Low-performing = G3 < 10.
"""
import sqlite3
from pathlib import Path
import matplotlib
matplotlib.use("Agg")            # save charts to files, no window needed
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "student_performance.db"
CH = ROOT / "reports" / "charts"
CH.mkdir(parents=True, exist_ok=True)

con = sqlite3.connect(DB)
df = pd.read_sql_query("SELECT * FROM v_student_performance", con)
con.close()

BLUE, RED, GREY = "#1f4e79", "#c0392b", "#7f8c8d"
ORDER = ["Fail", "Sufficient", "Good", "Very Good", "Excellent"]
tables = []

def save(fig, name):
    fig.tight_layout()
    fig.savefig(CH / name, dpi=150)
    plt.close(fig)

def labels(ax, fmt="{:.2f}"):
    for p in ax.patches:
        ax.annotate(fmt.format(p.get_height()), (p.get_x() + p.get_width() / 2, p.get_height()),
                    ha="center", va="bottom", fontsize=9)

# ---------- KPIs ----------
kpi = {
    "Total records": len(df),
    "Average G1": round(df.G1.mean(), 2),
    "Average G2": round(df.G2.mean(), 2),
    "Average final grade (G3)": round(df.G3.mean(), 2),
    "Median final grade (G3)": float(df.G3.median()),
    "Pass count (G3 >= 10)": int((df.G3 >= 10).sum()),
    "Pass percentage": round(100 * (df.G3 >= 10).mean(), 2),
    "Low-performing records (G3 < 10)": int(df.low_performing.sum()),
    "Low-performing percentage": round(100 * df.low_performing.mean(), 2),
    "Average absences": round(df.absences.mean(), 2),
}
pd.Series(kpi, name="value").rename_axis("kpi").reset_index().to_csv(ROOT / "reports" / "kpi_summary.csv", index=False)
tables.append(("KPIs", pd.Series(kpi, name="value").to_string()))

# ---------- Chart 1: G3 distribution ----------
fig, ax = plt.subplots(figsize=(8, 4.5))
counts = df.G3.value_counts().reindex(range(0, 20), fill_value=0)
ax.bar(counts.index, counts.values, color=[RED if g < 10 else BLUE for g in counts.index])
ax.set_xticks(range(0, 20)); ax.set_xlabel("Final grade (G3)"); ax.set_ylabel("Number of records")
ax.set_title("Distribution of final grades (red = below pass mark of 10)")
save(fig, "01_g3_distribution.png")

# ---------- Chart 2: average G1, G2, G3 ----------
avg = df[["G1", "G2", "G3"]].mean()
fig, ax = plt.subplots(figsize=(6, 4.5))
ax.bar(avg.index, avg.values, color=BLUE); labels(ax)
ax.set_ylim(0, 14); ax.set_ylabel("Average grade"); ax.set_title("Average grade at each assessment period")
save(fig, "02_avg_g1_g2_g3.png")
tables.append(("Average G1, G2, G3", avg.round(2).to_string()))

# ---------- Chart 3: performance categories ----------
cat = df.performance_category.value_counts().reindex(ORDER)
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.bar(cat.index, cat.values, color=[RED, GREY, BLUE, BLUE, BLUE])
ax.set_ylabel("Number of records"); ax.set_title("Records by performance category")
for i, v in enumerate(cat.values):
    ax.text(i, v, f"{v}\n({100*v/len(df):.1f}%)", ha="center", va="bottom", fontsize=9)
ax.set_ylim(0, cat.max() * 1.2)
save(fig, "03_performance_categories.png")
tables.append(("Performance categories", cat.to_string()))

# ---------- Group charts (average G3 + % low-performing) ----------
def group_chart(col, order, xlabel, fname, title, xt=None):
    g = df.groupby(col).agg(records=("G3", "size"), avg_g3=("G3", "mean"),
                            pct_low=("low_performing", lambda s: 100 * s.mean())).reindex(order).round(2)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    axes[0].bar([str(i) for i in g.index], g.avg_g3, color=BLUE); labels(axes[0])
    axes[0].set_ylim(0, 16); axes[0].set_xlabel(xlabel); axes[0].set_ylabel("Average final grade (G3)")
    axes[0].set_title("Average final grade")
    axes[1].bar([str(i) for i in g.index], g.pct_low, color=RED); labels(axes[1], "{:.1f}%")
    axes[1].set_ylim(0, max(g.pct_low) * 1.2); axes[1].set_xlabel(xlabel)
    axes[1].set_ylabel("% low-performing (G3 < 10)"); axes[1].set_title("Low-performing share")
    fig.suptitle(title)
    save(fig, fname)
    tables.append((title, g.to_string()))
    return g

group_chart("absence_band", ["0", "1-5", "6-10", "11+"], "Absences (number of school absences)",
            "04_absences.png", "Absences and final grade")
group_chart("studytime", [1, 2, 3, 4], "Study time (1 = <2h, 2 = 2-5h, 3 = 5-10h, 4 = >10h per week)",
            "05_studytime.png", "Weekly study time and final grade")
group_chart("failures", [0, 1, 2, 3], "Past class failures", "06_failures.png", "Past failures and final grade")
group_chart("school", ["GP", "MS"], "School (GP = Gabriel Pereira, MS = Mousinho da Silveira)",
            "07_school.png", "School and final grade")
group_chart("higher", ["no", "yes"], "Wants to take higher education", "08_higher.png",
            "Higher-education aspiration and final grade")

# ---------- Chart 9: absences vs G3 scatter ----------
fig, ax = plt.subplots(figsize=(7.5, 4.8))
ax.scatter(df.absences, df.G3, alpha=0.4, color=BLUE, s=18)
ax.axhline(10, color=RED, linestyle="--", linewidth=1, label="Pass mark (10)")
ax.set_xlabel("Absences"); ax.set_ylabel("Final grade (G3)"); ax.legend()
ax.set_title("Absences vs final grade (each dot = one record)")
save(fig, "09_absences_scatter.png")

# ---------- Other attributes (meaningful extras) ----------
extra = []
for col in ["sex", "address", "schoolsup", "internet", "paid", "romantic", "Medu"]:
    g = df.groupby(col).agg(records=("G3", "size"), avg_g3=("G3", "mean"),
                            pct_low=("low_performing", lambda s: 100 * s.mean())).round(2)
    g.insert(0, "attribute", col); extra.append(g.reset_index().rename(columns={col: "value"}))
tables.append(("Other attributes (average G3 and % low-performing)", pd.concat(extra).to_string(index=False)))

# ---------- Correlations with G3 ----------
cols = ["absences", "studytime", "failures", "G1", "G2", "Medu", "Fedu", "age", "goout", "Dalc", "Walc", "health"]
corr = pd.DataFrame({"pearson": df[cols].corrwith(df.G3),
                     "spearman": df[cols].rank().corrwith(df.G3.rank())}).round(3).sort_values("pearson")
tables.append(("Correlation with final grade G3 (association only, not causation)", corr.to_string()))
fig, ax = plt.subplots(figsize=(7.5, 5))
c = corr.pearson
ax.barh(c.index, c.values, color=[RED if v < 0 else BLUE for v in c.values])
ax.axvline(0, color="black", linewidth=0.8); ax.set_xlabel("Pearson correlation with G3")
ax.set_title("Correlation of attributes with final grade")
save(fig, "10_correlations.png")

# ---------- G3 = 0 records ----------
z = df[df.G3 == 0]
tables.append(("Records with G3 = 0", f"count = {len(z)}, with absences = 0: {(z.absences == 0).sum()}, "
                                      f"school MS: {(z.school == 'MS').sum()}"))
# ---------- Grade change ----------
chg = (df.G3 - df.G1)
tables.append(("Change G3 - G1", f"improved: {(chg>0).sum()}, same: {(chg==0).sum()}, dropped: {(chg<0).sum()}, "
                                f"mean change: {chg.mean():.2f}"))

out = "\n\n".join(f"### {t}\n{b}" for t, b in tables)
(ROOT / "reports" / "analysis_tables.txt").write_text(out)
print(out)
print("\nCharts saved in reports/charts/:", sorted(p.name for p in CH.glob('*.png')))
