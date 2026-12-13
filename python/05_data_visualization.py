import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
orders = pd.read_csv("../dataset/cleaned_data/orders_cleaned.csv")

orders["Order Date"] = pd.to_datetime(orders["Order Date"])
orders["Year"] = orders["Order Date"].dt.year
orders["Month"] = orders["Order Date"].dt.to_period("M").astype(str)

sns.set_theme(style="whitegrid")

# 1. Sales by Category
category_sales = orders.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
sns.barplot(x=category_sales.index, y=category_sales.values)
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("../reports/sales_by_category.png")
plt.show()

# 2. Profit by Category
category_profit = orders.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8, 5))
sns.barplot(x=category_profit.index, y=category_profit.values)
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.tight_layout()
plt.savefig("../reports/profit_by_category.png")
plt.show()

# 3. Sales by Region
region_sales = orders.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8, 5))
sns.barplot(x=region_sales.index, y=region_sales.values)
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("../reports/sales_by_region.png")
plt.show()

# 4. Monthly Sales Trend
monthly_sales = orders.groupby("Month")["Sales"].sum()

plt.figure(figsize=(12, 5))
sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../reports/monthly_sales.png")
plt.show()

# 5. Yearly Sales
yearly_sales = orders.groupby("Year")["Sales"].sum()

plt.figure(figsize=(8, 5))
sns.barplot(x=yearly_sales.index.astype(str), y=yearly_sales.values)
plt.title("Yearly Sales Analysis")
plt.xlabel("Year")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("../reports/yearly_sales.png")
plt.show()

# 6. Discount vs Profit
plt.figure(figsize=(8, 5))
sns.scatterplot(data=orders, x="Discount", y="Profit", alpha=0.5)
plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("../reports/discount_vs_profit.png")
plt.show()

# 7. Sales Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=orders, x="Sales", bins=30, kde=True)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("../reports/sales_distribution.png")
plt.show()

print("All charts created successfully!")
