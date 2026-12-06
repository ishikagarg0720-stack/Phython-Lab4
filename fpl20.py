import pandas as pd

# Read number of student records
n = int(input().strip())

records = []
for _ in range(n):
    data = input().split()
    name = data[0]
    marks = float(data[1])
    attendance = float(data[2])
    records.append({"Name": name, "Marks": marks, "Attendance": attendance})

# Store records in a Pandas DataFrame
df = pd.DataFrame(records)

# Filter eligible students (marks >= 60 and attendance >= 75)
eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

# Check if any student qualifies
if eligible.empty:
    print("No Eligible Students")
else:
    # Sort by Marks descending, then Name alphabetically (ascending)
    eligible_sorted = eligible.sort_values(
        by=["Marks", "Name"], ascending=[False, True]
    )
    print("Eligible Students:")
    print(eligible_sorted.to_string(index=False))
    print(f"Total Eligible Count: {len(eligible_sorted)}")

# ==========================================
# THREE SAMPLE INPUT/OUTPUT PAIRS
# ==========================================

# Sample 1: Standard eligible and ineligible students
# Input:
# 4
# Aarav 85 90
# Diya 55 80
# Kabir 72 75
# Meera 90 65
#
# Output:
# Eligible Students:
#  Name  Marks  Attendance
# Aarav   85.0        90.0
# Kabir   72.0        75.0
# Total Eligible Count: 2

# Sample 2: Tied marks sorted alphabetically
# Input:
# 4
# Riya 80 85
# Aman 80 90
# Zoya 92 88
# Dev 75 70
#
# Output:
# Eligible Students:
# Name  Marks  Attendance
# Zoya   92.0        88.0
# Aman   80.0        90.0
# Riya   80.0        85.0
# Total Eligible Count: 3

# Sample 3: No eligible students
# Input:
# 3
# Neha 58 95
# Rohan 88 70
# Tara 45 60
#
# Output:
# No Eligible Students
