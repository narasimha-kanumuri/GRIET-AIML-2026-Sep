# Sprint S1: independent attendance appeal / three-rule mask
import pandas as pd
source = pd.read_csv("student_records.csv")
ATTENDANCE_CUTOFF = 75
appeal = source[
    (source["Attendance"] < ATTENDANCE_CUTOFF)
    & (source["Marks"] >= 60)
    & (source["Backlogs"] == 0)
].sort_values("Marks", ascending=False)
print("Appeal candidates:", len(appeal))
print(appeal[["Name", "Marks", "Attendance", "Backlogs"]].to_string(index=False))

# Sprint S2: status categories, explicitly ordered rules
conditions = [source["Marks"] >= 75, source["Marks"] >= 40]
import numpy as np
source["Status"] = np.select(conditions, ["Distinction", "Pass"], default="Fail")
proportions = source["Status"].value_counts(normalize=True).sort_index()
assert abs(proportions.sum() - 1) < 1e-10
print("Status proportions:\n", proportions.round(3).to_string())

# Sprint S3: defend a finding with concrete evidence
mean_marks = source["Marks"].mean()
median_marks = source["Marks"].median()
print(f"Marks: mean={mean_marks:.2f}, median={median_marks:.2f}; gap={mean_marks-median_marks:+.2f}")
print("Interpret the gap cautiously: it is not proof of causation or the shape by itself.")
appeal.to_csv("sprint_attendance_appeals.csv", index=False)
print("Saved sprint_attendance_appeals.csv")
