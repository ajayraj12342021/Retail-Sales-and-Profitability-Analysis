import pandas as pd

# Load cleaned dataset
orders = pd.read_csv("../dataset/cleaned_data/orders_cleaned.csv")

# 1. Overall business performance
print("TOTAL SALES:", orders["Sales"].sum())
print("TOTAL PROFIT:", orders["Profit"].sum())
print("TOTAL QUANTITY:", orders["Quantity"].sum())
print("TOTAL ORDERS:", orders["Order ID"].nunique())
print("TOTAL CUSTOMERS:", orders["Customer ID"].nunique())

# 2. Profit margin
profit_margin = (orders["Profit"].sum() / orders["Sales"].sum()) * 100
print("\nPROFIT MARGIN:", round(profit_margin, 2), "%")

# 3. Sales by category
print("\nSALES BY CATEGORY")
print(orders.groupby("Category")["Sales"].sum().sort_values(ascending=False))

# 4. Profit by category
print("\nPROFIT BY CATEGORY")
print(orders.groupby("Category")["Profit"].sum().sort_values(ascending=False))

# 5. Sales by region
print("\nSALES BY REGION")
print(orders.groupby("Region")["Sales"].sum().sort_values(ascending=False))

# 6. Profit by region
print("\nPROFIT BY REGION")
print(orders.groupby("Region")["Profit"].sum().sort_values(ascending=False))

# 7. Sales by customer segment
print("\nSALES BY SEGMENT")
print(orders.groupby("Segment")["Sales"].sum())

# 8. Top 10 profitable products
print("\nTOP 10 PRODUCTS BY PROFIT")
print(orders.groupby("Product Name")["Profit"].sum().sort_values(ascending=False).head(10))

# 9. Loss-making products
print("\nLOSS-MAKING PRODUCTS")
print(orders.groupby("Product Name")["Profit"].sum().sort_values().head(10))

# 10. Monthly sales
orders["Order Date"] = pd.to_datetime(orders["Order Date"])
orders["Month"] = orders["Order Date"].dt.to_period("M")

print("\nMONTHLY SALES")
print(orders.groupby("Month")["Sales"].sum())

# 11. Yearly sales analysis
orders["Year"] = orders["Order Date"].dt.year

print("\nYEARLY SALES")
yearly_sales = orders.groupby("Year")["Sales"].sum()
print(yearly_sales)

# Yearly profit analysis
print("\nYEARLY PROFIT")
yearly_profit = orders.groupby("Year")["Profit"].sum()
print(yearly_profit)

# Year with highest sales
print("\nYEAR WITH HIGHEST SALES")
print(yearly_sales.idxmax())

# Year with lowest sales
print("\nYEAR WITH LOWEST SALES")
print(yearly_sales.idxmin())

