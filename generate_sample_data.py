"""
OPTIONAL helper: creates a SAMPLE dataset (dataset/sales_data.csv) in the same
column format as the Kaggle "Sample - Superstore" file, so the project runs
end to end without downloading anything.

The data is SYNTHETIC. For the real project, download the Superstore dataset
from Kaggle, rename it to sales_data.csv and replace the file in dataset/.
"""
import numpy as np
import pandas as pd
import os

rng = np.random.default_rng(42)

categories = {
    "Furniture": ["Chairs", "Tables", "Bookcases", "Furnishings"],
    "Office Supplies": ["Paper", "Binders", "Storage", "Labels", "Art"],
    "Technology": ["Phones", "Accessories", "Copiers", "Machines"],
}
price_scale = {"Furniture": 260, "Office Supplies": 40, "Technology": 330}
regions = ["West", "East", "Central", "South"]
region_w = [0.32, 0.29, 0.23, 0.16]

# Build a product catalogue
products = []
for cat, subs in categories.items():
    for sub in subs:
        for n in range(1, 9):
            products.append((cat, sub, f"{sub} Item {n:02d}"))

days = pd.date_range("2014-01-01", "2017-12-30", freq="D")
rows = []
order_no = 1

for d in days:
    # weekly + yearly seasonality + slow growth, with a busy Nov/Dec
    season = 1 + 0.35 * (d.month in (11, 12)) + 0.15 * (d.month in (3, 9))
    weekday = 1.15 if d.dayofweek < 5 else 0.8
    growth = 1 + 0.0004 * (d - days[0]).days
    n_orders = rng.poisson(3.4 * season * weekday * growth)

    for _ in range(n_orders):
        cat, sub, name = products[rng.integers(len(products))]
        qty = int(rng.integers(1, 8))
        discount = float(rng.choice([0, 0, 0, 0.1, 0.2, 0.3]))
        unit = price_scale[cat] * rng.lognormal(0, 0.55)
        sales = round(unit * qty * (1 - discount), 4)
        margin = rng.normal(0.14, 0.18) - discount * 0.6
        profit = round(sales * margin, 4)
        region = rng.choice(regions, p=region_w)
        rows.append({
            "Row ID": len(rows) + 1,
            "Order ID": f"CA-{d.year}-{order_no:06d}",
            "Order Date": d.strftime("%m/%d/%Y"),
            "Ship Date": (d + pd.Timedelta(days=int(rng.integers(2, 8)))).strftime("%m/%d/%Y"),
            "Ship Mode": rng.choice(["Standard Class", "Second Class", "First Class", "Same Day"],
                                    p=[0.6, 0.2, 0.15, 0.05]),
            "Customer ID": f"CU-{rng.integers(1000, 2000)}",
            "Segment": rng.choice(["Consumer", "Corporate", "Home Office"], p=[0.52, 0.30, 0.18]),
            "Country": "United States",
            "Region": region,
            "Category": cat,
            "Sub-Category": sub,
            "Product Name": name,
            "Sales": sales,
            "Quantity": qty,
            "Discount": discount,
            "Profit": profit,
        })
        order_no += 1

df = pd.DataFrame(rows)

os.makedirs("dataset", exist_ok=True)
df.to_csv("dataset/sales_data.csv", index=False)
print(f"Sample dataset created: dataset/sales_data.csv ({len(df)} rows)")
