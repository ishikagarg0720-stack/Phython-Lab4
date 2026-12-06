import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Read number of records
n = int(input().strip())

labels = []
sales = []

for _ in range(n):
    parts = input().split()
    labels.append(parts[0])
    sales.append(float(parts[1]))

# Store in a Pandas DataFrame preserving input order
df = pd.DataFrame({"Label": labels, "Sales": sales})

# Calculate total sales and find the label with the highest sales (first occurrence on tie)
total_sales = df["Sales"].sum()
max_idx = df["Sales"].idxmax()
highest_label = df.loc[max_idx, "Label"]
highest_sales = df.loc[max_idx, "Sales"]

print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales: {highest_label} ({highest_sales:.2f})")

# 1. Matplotlib Line Chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o", linestyle="-", color="b")
plt.title("Sales Trend by Label")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# 2. Seaborn Bar Chart
plt.figure(figsize=(8, 5))
sns.barplot(x="Label", y="Sales", data=df, order=df["Label"])
plt.title("Sales Comparison by Label")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

# ==========================================
# THREE SAMPLE INPUT/OUTPUT PAIRS
# ==========================================

# Sample 1: Standard sales data (Used to generate submitted PNG charts)
# Input:
# 4
# Q1 1200.50
# Q2 1850.75
# Q3 1500.00
# Q4 2100.25
#
# Output:
# Total Sales: 6651.50
# Highest Sales: Q4 (2100.25)

# Sample 2: Tied highest sales (selects first record)
# Input:
# 4
# Jan 500.00
# Feb 950.50
# Mar 950.50
# Apr 700.00
#
# Output:
# Total Sales: 3101.00
# Highest Sales: Feb (950.50)

# Sample 3: Minimum records (n = 2) with zero sales
# Input:
# 2
# StoreA 0.00
# StoreB 345.60
#
# Output:
# Total Sales: 345.60
# Highest Sales: StoreB (345.60)
