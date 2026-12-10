import pandas as pd
import os

print("SALES EXPLORATORY DATA ANALYSIS")

data = pd.read_csv("output/cleaned_sales.csv")
data["Order Date"] = pd.to_datetime(data["Order Date"])

os.makedirs("output", exist_ok=True)

# Total business performance
print("\nBUSINESS SUMMARY")
print("Total Revenue:", round(data["Sales"].sum(), 2))
print("Total Orders:", data.shape[0])
print("Total Quantity:", data["Quantity"].sum())
print("Total Profit:", round(data["Profit"].sum(), 2))

# Category-wise sales
category_sales = data.groupby("Category")["Sales"].sum()
print("\nCATEGORY-WISE SALES")
print(category_sales)

# Region-wise sales
region_sales = data.groupby("Region")["Sales"].sum()
print("\nREGION-WISE SALES")
print(region_sales)

# Product-wise sales
product_sales = data.groupby("Product Name")["Sales"].sum()
print("\nTOP 10 PRODUCTS")
print(product_sales.sort_values(ascending=False).head(10))

# Daily sales
daily_sales = data.groupby(
    data["Order Date"].dt.normalize()
)["Sales"].sum().reset_index()
daily_sales.columns = ["Order Date", "Sales"]

# Fill dates with no orders as zero sales
all_dates = pd.date_range(
    daily_sales["Order Date"].min(),
    daily_sales["Order Date"].max(),
    freq="D"
)

daily_sales = (
    daily_sales.set_index("Order Date")
    .reindex(all_dates, fill_value=0)
    .rename_axis("Order Date")
    .reset_index()
)

# Monthly sales
monthly_sales = daily_sales.copy()
monthly_sales["Month"] = (
    monthly_sales["Order Date"].dt.to_period("M").astype(str)
)
monthly_sales = monthly_sales.groupby("Month")["Sales"].sum().reset_index()

# Save analysis files
category_sales.to_csv("output/category_sales.csv")
region_sales.to_csv("output/region_sales.csv")
daily_sales.to_csv("output/daily_sales.csv", index=False)
monthly_sales.to_csv("output/monthly_sales.csv", index=False)

print("\nDAILY SALES")
print(daily_sales.head())

print("\nMONTHLY SALES")
print(monthly_sales.head())

print("\nEDA COMPLETED SUCCESSFULLY")
