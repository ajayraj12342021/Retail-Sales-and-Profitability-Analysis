import pandas as pd
import numpy as np

file = "../dataset/raw_data/Sample - Superstore.xls"

orders = pd.read_excel(file, sheet_name="Orders")
people = pd.read_excel(file, sheet_name="People")
returns = pd.read_excel(file, sheet_name="Returns")

print("DATASET SHAPE")
print(orders.shape)

print("\nFIRST 5 ROWS")
print(orders.head())

print("\nCOLUMN NAMES")
print(orders.columns.tolist())

print("\nDATA TYPES")
print(orders.dtypes)

print("\nMISSING VALUES")
print(orders.isnull().sum())

print("\nDUPLICATE ROWS")
print(orders.duplicated().sum())

print("\nSTATISTICAL SUMMARY")
print(orders.describe())

print("\nUNIQUE VALUES")
print("Orders:", orders["Order ID"].nunique())
print("Customers:", orders["Customer ID"].nunique())
print("Products:", orders["Product ID"].nunique())
print("Categories:", orders["Category"].nunique())

print("ORDERS MISSING VALUES")
print(orders.isnull().sum())

print("\nPEOPLE MISSING VALUES")
print(people.isnull().sum())

print("\nRETURNS MISSING VALUES")
print(returns.isnull().sum())

print("\nTOTAL MISSING VALUES")
print("Orders:", orders.isnull().sum().sum())
print("People:", people.isnull().sum().sum())
print("Returns:", returns.isnull().sum().sum())