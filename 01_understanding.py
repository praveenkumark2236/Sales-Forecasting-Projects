import pandas as pd
import os

print("SALES DATA UNDERSTANDING")

file_path = "dataset/sales_data.csv"

if not os.path.exists(file_path):
    raise FileNotFoundError("sales_data.csv not found in dataset folder")

# The Kaggle Superstore CSV is not UTF-8 encoded, so fall back to latin-1
try:
    data = pd.read_csv(file_path)
except UnicodeDecodeError:
    data = pd.read_csv(file_path, encoding="latin-1")

print("\nFIRST FIVE RECORDS")
print(data.head())

print("\nLAST FIVE RECORDS")
print(data.tail())

print("\nDATASET SHAPE")
print(data.shape)

print("\nCOLUMN NAMES")
print(data.columns.tolist())

print("\nDATA TYPES")
print(data.dtypes)

print("\nDATASET INFORMATION")
data.info()

print("\nMISSING VALUES")
print(data.isnull().sum())

print("\nDUPLICATE RECORDS")
print(data.duplicated().sum())

print("\nSALES STATISTICS")
print(data["Sales"].describe())

print("\nDATE RANGE")
dates = pd.to_datetime(data["Order Date"], errors="coerce")
print("Start Date:", dates.min())
print("End Date:", dates.max())

print("\nDATA UNDERSTANDING COMPLETED")
