# Day 4 | Hospital OPD | Reverse Homework (STUDENT)
**Mode: REVERSE.** You are given the raw visit file **and** two result files. Reconstruct the calculation that produces the targets. Do not change the source or targets to make them match.

## Files provided by teacher
- `hospital_opd.csv`: one visit per row; `VisitID`, `Department`, `Slot`, `FeeINR`.
- `expected_department_summary.csv`: Department, Visits, TotalFeeINR (one row per department).
- `expected_busiest_slot.csv`: Slot, Visits (one row; ties resolved alphabetically).

These are synthetic records, not real patient information. `FeeINR` means billed visit fee, **not** hospital profit. Today's file is intentionally clean; cleaning is not part of this exercise.

## Deliverable
Write `D04_rollnumber_homework.py` or a well-labeled notebook, plus a short `D04_rollnumber_explanation.md`:
1. Load the three CSVs and show the raw file's row count and column names.
2. Rebuild the department visit counts and total fee sums using Pandas.
3. Find the busiest slot using visit counts. If tied, choose the alphabetically first slot.
4. Assert that your computed department table equals the provided department target (same column names, sort by Department).
5. Assert that the busiest slot equals its given target.
6. Prove `sum(department Visits) == number of visit rows` and `sum(department TotalFeeINR) == sum(raw FeeINR)`.
7. In 100–150 words, explain why a count and a sum measure different things, what a target comparison proves and does not prove, and why total fees are not profit.

## Submission checklist
Code runs without manual edits to the provided CSVs; your roll number is in filename; screenshots alone are insufficient; both target comparisons are explicit and pass; there are two arithmetic checks; explanation uses INR/visits correctly. Submit by instructor's announced due date (no due date is specified here).

## Grading (20 points)
Read/structure (3); department count and total fees (5); busiest slot and tie rule (3); exact reverse-target verification (4); reconciliation checks (3); explanation (2). No answer key is provided in student materials.
