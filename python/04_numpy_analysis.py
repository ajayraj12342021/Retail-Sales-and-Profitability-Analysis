import pandas as pd
import numpy as np

# Load cleaned dataset
orders = pd.read_csv("../dataset/cleaned_data/orders_cleaned.csv")

# Convert columns into NumPy arrays
sales = orders["Sales"].to_numpy()
profit = orders["Profit"].to_numpy()
discount = orders["Discount"].to_numpy()
quantity = orders["Quantity"].to_numpy()

# 1. Total sales and profit
print("TOTAL SALES:", np.sum(sales))
print("TOTAL PROFIT:", np.sum(profit))

# 2. Average sales and profit
print("\nAVERAGE SALES:", round(np.mean(sales), 2))
print("AVERAGE PROFIT:", round(np.mean(profit), 2))

# 3. Maximum and minimum sales
print("\nHIGHEST SALE:", np.max(sales))
print("LOWEST SALE:", np.min(sales))

# 4. Median sales
print("\nMEDIAN SALES:", np.median(sales))

# 5. Standard deviation
print("\nSALES STANDARD DEVIATION:", round(np.std(sales), 2))

# 6. Discount analysis
print("\nAVERAGE DISCOUNT:", round(np.mean(discount), 2))
print("MAXIMUM DISCOUNT:", np.max(discount))

# 7. Quantity analysis
print("\nTOTAL QUANTITY:", np.sum(quantity))
print("AVERAGE QUANTITY:", round(np.mean(quantity), 2))

# 8. Count profitable and loss-making records
print("\nPROFITABLE RECORDS:", np.sum(profit > 0))
print("LOSS-MAKING RECORDS:", np.sum(profit < 0))

# 9. Calculate profit margin
profit_margin = (np.sum(profit) / np.sum(sales)) * 100
print("\nPROFIT MARGIN:", round(profit_margin, 2), "%")

# 10. Find sales above average
above_average = sales[sales > np.mean(sales)]
print("\nSALES ABOVE AVERAGE:", len(above_average))
