"""
GRIET AI/ML - Day 3 - Student Database Explorer
Data generator. Type this file, run it once, then never touch it again.
Every student gets the SAME COLUMNS and DIFFERENT VALUES.
Your roll number is the seed. Your file is yours.
No internet. No account. No API key.
"""
import random
import csv
# ---------------------------------------------------------------
# 1. YOUR SEED. Change this to YOUR roll number digits. Nothing else.
# ---------------------------------------------------------------
ROLL_SEED = 24001            # <-- CHANGE THIS to your roll number
N_STUDENTS = 40
random.seed(ROLL_SEED)
FIRST = ["Aarav", "Divya", "Rehan", "Sneha", "Karthik", "Meghana", "Vivek",
         "Anusha", "Farhan", "Lasya", "Nikhil", "Pooja", "Rahul", "Swathi",
         "Yashwanth", "Keerthi", "Imran", "Bhavana", "Sandeep", "Tejaswi"]
LAST = ["Reddy", "Sharma", "Rao", "Khan", "Naidu", "Verma", "Chowdary",
        "Iyer", "Gupta", "Prasad"]
BRANCH = ["CSE", "ECE", "EEE", "MECH", "CIVIL"]
SECTION = ["A", "B", "C"]
HOSTEL = ["Hosteller", "Day Scholar"]
rows = []
used_names = set()
for i in range(N_STUDENTS):
    # unique-ish name
    while True:
        name = random.choice(FIRST) + " " + random.choice(LAST)
        if name not in used_names:
            used_names.add(name)
            break
    branch = random.choice(BRANCH)
    section = random.choice(SECTION)
    hostel = random.choice(HOSTEL)
    # attendance percentage, one decimal
    attendance = round(random.uniform(58.0, 98.0), 1)
    # marks out of 100, loosely correlated with attendance
    base = (attendance - 58) * 1.4 + random.gauss(28, 11)
    marks = int(max(18, min(99, base)))
    # study hours per week
    study_hours = round(random.uniform(2.0, 22.0), 1)
    # backlogs - more likely when marks are low
    if marks < 40:
        backlogs = random.choice([1, 1, 2, 2, 3])
    elif marks < 55:
        backlogs = random.choice([0, 0, 1, 1])
    else:
        backlogs = random.choice([0, 0, 0, 0, 1])
    # a few records are deliberately incomplete - this is REAL data behaviour
    # -1 means "not recorded", NOT zero. Remember this. It will bite you later.
    if random.random() < 0.10:
        study_hours = -1
    rows.append({
        "RollNo": f"24{branch[:2].upper()}{1000 + i}",
        "Name": name,
        "Branch": branch,
        "Section": section,
        "Attendance": attendance,
        "Marks": marks,
        "StudyHours": study_hours,
        "Backlogs": backlogs,
        "Residence": hostel,
    })
with open("student_records.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
print("Created student_records.csv with", len(rows), "rows.")
print("Seed used:", ROLL_SEED)
print()
print("Now open the file in Excel or Notepad and LOOK at it.")
print("Answer out loud before writing any code:")
print("  1. How many columns are text? How many are numbers?")
print("  2. Which column would you sort by to find the topper?")
print("  3. Is StudyHours ever negative? What could that mean?")