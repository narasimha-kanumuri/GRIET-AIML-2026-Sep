# M01 - read the table, check its shape and labels

import pandas as pd
import matplotlib
matplotlib.use("Agg")  # save charts without needing a window
import matplotlib.pyplot as plt

ATTENDANCE_CUTOFF = 75
PASS_MARK = 40

df = pd.read_csv("student_records.csv")

assert df.shape == (40, 9), f"Unexpected table size: {df.shape}"
assert df["RollNo"].is_unique, "Duplicate student identifiers"

print("M01 shape:", df.shape)
print("M01 columns:", list(df.columns))

# M02 - one column vs a table; keep entire rows when filtering

print("M02 first three:\n", df[["Name", "Marks"]].head(3).to_string(index=False))

shortage = df[df["Attendance"] < ATTENDANCE_CUTOFF]
risk = df[(df["Attendance"] < ATTENDANCE_CUTOFF) & (df["Backlogs"] >= 1)]

assert set(risk["RollNo"]).issubset(set(shortage["RollNo"]))

print("M02 shortage / at risk:", len(shortage), len(risk))

top_five = df.sort_values("Marks", ascending=False).head(5)

print("M02 top five:\n", top_five[["Name", "Marks"]].to_string(index=False))


# M03 - decide what 'missing' means BEFORE taking an average

naive_hours = df["StudyHours"].mean()
missing_hours = int(df["StudyHours"].eq(-1).sum())

df["StudyHours"] = pd.to_numeric(df["StudyHours"].replace(-1, float("nan")))

honest_hours = df["StudyHours"].mean()  # skipna=True by default

assert int(df["StudyHours"].isna().sum()) == missing_hours

print(f"M03 hours naive={naive_hours:.2f}, honest={honest_hours:.2f}, missing={missing_hours}")
print("M03 marks mean / median:", round(df["Marks"].mean(), 2), df["Marks"].median())
print("M03 marks summary:\n", df["Marks"].describe().round(2).to_string())
print("M03 branch counts:\n", df["Branch"].value_counts().to_string())


# M04 - reusable questions; a groupby here is a borrowed Day 4 preview

def toppers(data, n=5):
    return data.sort_values("Marks", ascending=False).head(n)

def at_risk(data):
    return data[(data["Attendance"] < ATTENDANCE_CUTOFF) & (data["Backlogs"] >= 1)]

def shortage_list(data):
    return data[data["Attendance"] < ATTENDANCE_CUTOFF].sort_values("Attendance")

def branch_summary(data):
    out = pd.DataFrame({
        "Students": data["Branch"].value_counts(),
        "AvgMarks": data.groupby("Branch")["Marks"].mean().round(1),
        "AvgAttendance": data.groupby("Branch")["Attendance"].mean().round(1),
    })
    return out.sort_values("AvgMarks", ascending=False)

def column_story(data, column):
    series = data[column]
    if column in ("Backlogs",):  # counts matter more than average for a count category
        return series.value_counts().sort_index()
    if pd.api.types.is_numeric_dtype(series):
        return series.describe().round(2)
    return series.value_counts()

print("M04 branch summary:\n", branch_summary(df).to_string())
print("M04 residence story:\n", column_story(df, "Residence").to_string())
print("M04 backlogs story:\n", column_story(df, "Backlogs").to_string())


# M05 - print evidence, export two CSVs and one informative PNG
print("\n=== STUDENT DATABASE EXPLORER ===")
print(f"Rows={len(df)} Columns={len(df.columns)} Threshold={ATTENDANCE_CUTOFF}%")
print(f"Missing StudyHours={missing_hours}; measured={df['StudyHours'].count()}")
print("Top five:\n", toppers(df)[["Name", "Branch", "Marks", "Attendance"]].to_string(index=False))
print("Shortage:\n", shortage_list(df)[["Name", "Attendance"]].to_string(index=False))
print("At risk:\n", at_risk(df)[["Name", "Attendance", "Backlogs"]].to_string(index=False))
print("Branch averages:\n", branch_summary(df).to_string())
print("Marks story:\n", column_story(df, "Marks").to_string())
print(f"Pass rate={(df['Marks'] >= PASS_MARK).mean():.1%}")

at_risk(df).to_csv("report_at_risk.csv", index=False)
branch_summary(df).to_csv("report_branch_summary.csv", index=True)

fig, axes = plt.subplots(1, 2, figsize=(11, 4))
axes[0].hist(df["Marks"], bins=8, edgecolor="black")
axes[0].axvline(PASS_MARK, linestyle="--", label="Pass mark")
axes[0].set(xlabel="Marks out of 100", ylabel="Students", title="Distribution of marks")
axes[0].legend()

summary = branch_summary(df)
axes[1].bar(summary.index, summary["AvgMarks"], edgecolor="black")
axes[1].set(xlabel="Branch", ylabel="Mean marks / 100", title="Average by branch")

fig.tight_layout()
fig.savefig("report_class_overview.png", dpi=120)
plt.close(fig)

assert len(pd.read_csv("report_at_risk.csv")) == len(at_risk(df))
assert len(pd.read_csv("report_branch_summary.csv")) == df["Branch"].nunique()

print("Saved both CSVs and report_class_overview.png")