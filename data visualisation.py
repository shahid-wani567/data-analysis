import matplotlib.pyplot as plt

# DATASET

months = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug"
]

sales = [120, 150, 180, 140, 200, 220, 190, 250]

revenue = [12000, 15000, 18000, 14000,
           20000, 22000, 19000, 25000]

expenses = [7000, 8500, 9000, 8000,
            11000, 12000, 10000, 13000]

profit = []

for i in range(len(revenue)):
    profit.append(revenue[i] - expenses[i])

# PRODUCT DATA

products = ["Laptop", "Mobile", "Tablet", "Keyboard", "Mouse"]

product_sales = [80, 120, 60, 100, 90]

# DISPLAY INFORMATION

print("===== DATA VISUALIZATION DASHBOARD =====")

print("\nMonthly Sales Report")

for i in range(len(months)):
    print(months[i], "Sales:", sales[i])

total_sales = sum(sales)
total_revenue = sum(revenue)
total_expenses = sum(expenses)
total_profit = sum(profit)

print("\nTotal Sales:", total_sales)
print("Total Revenue: Rs.", total_revenue)
print("Total Expenses: Rs.", total_expenses)
print("Total Profit: Rs.", total_profit)

# CREATE DASHBOARD

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

fig.suptitle(
    "BUSINESS DATA VISUALIZATION DASHBOARD",
    fontsize=15
)

# GRAPH 1: MONTHLY SALES

axes[0, 0].bar(months, sales)

axes[0, 0].set_title("Monthly Sales")
axes[0, 0].set_xlabel("Months")
axes[0, 0].set_ylabel("Number of Sales")

# GRAPH 2: REVENUE AND EXPENSES

axes[0, 1].plot(
    months, revenue,
    marker="o",
    label="Revenue"
)

axes[0, 1].plot(
    months, expenses,
    marker="s",
    label="Expenses"
)

axes[0, 1].set_title("Revenue vs Expenses")
axes[0, 1].set_xlabel("Months")
axes[0, 1].set_ylabel("Amount (Rs.)")
axes[0, 1].legend()

# GRAPH 3: PROFIT ANALYSIS

axes[1, 0].bar(months, profit)

axes[1, 0].set_title("Monthly Profit")
axes[1, 0].set_xlabel("Months")
axes[1, 0].set_ylabel("Profit (Rs.)")

# GRAPH 4: PRODUCT SALES

axes[1, 1].pie(
    product_sales,
    labels=products,
    autopct="%1.1f%%"
)

axes[1, 1].set_title("Product Sales Distribution")

# ADJUST DASHBOARD

plt.tight_layout()

# SAVE DASHBOARD

plt.savefig("business_dashboard.png")

# DISPLAY DASHBOARD

plt.show()

print("\nDashboard created successfully!")
print("File saved as business_dashboard.png")
