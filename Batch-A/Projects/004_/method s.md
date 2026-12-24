# GRIET AI/ML · Day 04 — Method Names to Note Before Class

**Source:** Day 04 v3.0 solution files (STEP_00 to STEP_08), including the helper code they use.
**How to use:** Copy each name with its short meaning. Do not memorise syntax yet; you will learn *why* each one is needed during class.

> **Rule of thumb:** `name()` with brackets **does** something (method). `name` without brackets **tells** you something (property).

---

## Part 1 — Tools you already know (STEP_00 to STEP_04)

### Python basics
| # | Name | What it does |
|---|---|---|
| 1 | `print()` | Show a value on screen |
| 2 | `len()` | Count items or rows |
| 3 | `int()` | Turn a value into a whole number |
| 4 | `list()` | Turn something into a list |
| 5 | `.append()` | Add one item to the end of a list |
| 6 | `.items()` | Give a dictionary's key and value pairs together |
| 7 | `.join()` | Glue text pieces together with a separator |

### Pandas — reading and looking at tables
| # | Name | What it does |
|---|---|---|
| 8 | `pd.read_csv()` | Load a CSV file as a table (DataFrame) |
| 9 | `pd.DataFrame()` | Build a new table from rows |
| 10 | `.iterrows()` | Loop through a table one row at a time |
| 11 | `.loc[ ]` | Pick rows (by a condition) and columns (by name) |
| 12 | `.sum()` | Add up the values |
| 13 | `.sort_values()` | Sort rows by one or more columns |
| 14 | `.reset_index(drop=True)` | Renumber rows 0, 1, 2… and throw away the old numbers |
| 15 | `.equals()` | Check whether two tables are exactly the same |
| 16 | `.to_string(index=False)` | Print a table neatly without row numbers |

### Properties (no brackets)
| # | Name | What it tells you |
|---|---|---|
| 17 | `.columns` | The column names of a table |
| 18 | `.is_unique` | `True` if no value repeats in a column |

---

## Part 2 — New today (STEP_05 to STEP_08)

### STEP_05 — Joining tables
| # | Name | What it does |
|---|---|---|
| 19 | `.merge()` | Connect two tables using a common key column |
| | ↳ `on=` | Which key column to match |
| | ↳ `how='left'` / `'inner'` | Keep every row from the left table / keep only rows that match |
| | ↳ `validate='many_to_one'` | Stop with an error if the lookup table has a repeated key |
| | ↳ `indicator=True` | Add a `_merge` column showing whether each row matched |
| 20 | `.all()` | `True` only if every value is `True` |
| 21 | `.drop(columns=...)` | Remove a column |
| 22 | `.nunique()` | Count how many different values there are |
| 23 | `pd.concat()` | Stack tables on top of each other |
| 24 | `.copy()` | Make a safe copy so the original is not changed |
| 25 | `.notna()` | `True` where a value is not missing |

### STEP_06 — Grouping and ranking
| # | Name | What it does |
|---|---|---|
| 26 | `.groupby()` | Put rows into groups that share the same labels |
| | ↳ `as_index=False` | Keep the group labels as normal columns |
| 27 | `.agg()` | Calculate a summary (sum, count…) for each group, with your own column names |
| 28 | `.sort_values(ascending=[...])` | Sort several columns, each in its own direction |
| 29 | `.drop_duplicates()` | Keep only the first row for each value |
| 30 | `.iloc[ ]` | Pick a row by its position (0 = first) |

### STEP_07 — Pivot table and chart
| # | Name | What it does |
|---|---|---|
| 31 | `.pivot_table()` | Make a grid: rows = one label, columns = another, cells = a summary |
| | ↳ `index=`, `columns=`, `values=`, `aggfunc='sum'`, `fill_value=0` | Row labels, column labels, number to summarise, how to summarise, what to show in empty cells |
| 32 | `.sort_index()` | Sort by row labels (`axis=1` sorts column labels) |
| 33 | `.sum(axis=1)` | Add across each row |
| 34 | `.to_numpy()` | Turn the table into a plain grid of numbers |
| 35 | `matplotlib.use('Agg')` | Draw charts straight to a file, without opening a window |
| 36 | `plt.subplots()` | Create an empty figure and its axes |
| 37 | `.plot.bar()` | Draw a bar chart |
| 38 | `ax.set()` | Set the chart title and axis labels |
| 39 | `fig.tight_layout()` | Stop labels from overlapping |
| 40 | `fig.savefig()` | Save the chart as an image file |
| 41 | `plt.close()` | Close the figure and free memory |

### STEP_08 — IPL sprint
No new methods. You reuse `merge`, `groupby`, `agg`, `sort_values` and `drop_duplicates` on a new dataset.

---

### File-path helpers (just recognise them)
`Path()`, `.resolve()`, `.relative_to()` and `.stat()` find files and check them. They are not part of the analysis.
