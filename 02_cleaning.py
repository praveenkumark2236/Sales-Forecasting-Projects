import pandas as pd
import os

print("SALES DATA CLEANING")

# The Kaggle Superstore CSV is not UTF-8 encoded, so fall back to latin-1
try:
    data = pd.read_csv("dataset/sales_data.csv")
except UnicodeDecodeError:
    data = pd.read_csv("dataset/sales_data.csv", encoding="latin-1")

os.makedirs("output", exist_ok=True)

print("\nBEFORE CLEANING")
print("Records:", len(data))
print("Missing Values:")
print(data.isnull().sum())

# Remove duplicate rows
data = data.drop_duplicates()

# Convert date and sales columns
data["Order Date"] = pd.to_datetime(
    data["Order Date"],
    errors="coerce"
)

data["Sales"] = pd.to_numeric(
    data["Sales"],
    errors="coerce"
)

# Remove invalid dates and missing sales
data = data.dropna(subset=["Order Date", "Sales"])

# Save cleaned data
data.to_csv("output/cleaned_sales.csv", index=False)

print("\nAFTER CLEANING")
print("Records:", len(data))
print("Missing Values:")
print(data.isnull().sum())

print("\nCleaned dataset saved successfully!")
print("Location: output/cleaned_sales.csv")
