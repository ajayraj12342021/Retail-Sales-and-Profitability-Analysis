import pandas as pd

file = "../dataset/raw_data/Sample - Superstore.xls"

orders = pd.read_excel(file, sheet_name="Orders")
people = pd.read_excel(file, sheet_name="People")
returns = pd.read_excel(file, sheet_name="Returns")

# Remove duplicate rows
orders = orders.drop_duplicates()
people = people.drop_duplicates()
returns = returns.drop_duplicates()

# Handle missing values
orders["Postal Code"] = orders["Postal Code"].astype("string")
# Convert date columns
orders["Order Date"] = pd.to_datetime(orders["Order Date"])
orders["Ship Date"] = pd.to_datetime(orders["Ship Date"])

# Remove extra spaces from text columns
for col in orders.select_dtypes(include="object").columns:
    orders[col] = orders[col].str.strip()

# Save cleaned datasets
orders.to_csv("../dataset/cleaned_data/orders_cleaned.csv", index=False)
people.to_csv("../dataset/cleaned_data/people_cleaned.csv", index=False)
returns.to_csv("../dataset/cleaned_data/returns_cleaned.csv", index=False)

print("DATA CLEANING COMPLETED!")
print("Orders Shape:", orders.shape)
print("People Shape:", people.shape)
print("Returns Shape:", returns.shape)
print("\nMissing Values:")
print(orders.isnull().sum())
