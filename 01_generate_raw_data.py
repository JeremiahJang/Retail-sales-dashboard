"""
Generates a synthetic 3-year retail sales dataset with realistic messiness
(duplicates, inconsistent category casing, missing values, date format issues)
so the cleaning script has real problems to solve.

NOTE: This data is synthetically generated for portfolio purposes — it mimics
a real multi-year retail transactions dataset. Swap in your own real dataset
(e.g. Kaggle's "Superstore" or "Retail Sales" datasets) if you have one.
"""
import numpy as np
import pandas as pd

np.random.seed(42)

categories = ["Electronics", "Furniture", "Apparel", "Groceries", "Home & Garden", "Toys"]
regions = ["Northeast", "Midwest", "South", "West"]

N = 52000
dates = pd.date_range("2022-01-01", "2024-12-31", freq="D")
rows = []

for i in range(N):
    date = np.random.choice(dates)
    date = pd.Timestamp(date)
    month = date.month
    cat = np.random.choice(categories, p=[0.22, 0.12, 0.20, 0.20, 0.13, 0.13])

    # seasonality: Q4 boost, especially Electronics/Toys in Nov/Dec
    base_price = {"Electronics": 220, "Furniture": 340, "Apparel": 45,
                  "Groceries": 28, "Home & Garden": 65, "Toys": 30}[cat]
    seasonal_mult = 1.0
    if month in (11, 12) and cat in ("Electronics", "Toys"):
        seasonal_mult = 1.35
    elif month in (6, 7) and cat == "Home & Garden":
        seasonal_mult = 1.2

    qty = max(1, int(np.random.poisson(2)))
    unit_price = round(base_price * seasonal_mult * np.random.uniform(0.85, 1.15), 2)
    revenue = round(unit_price * qty, 2)

    region = np.random.choice(regions)

    # introduce messiness
    cat_messy = cat
    if np.random.rand() < 0.15:
        cat_messy = cat.lower() if np.random.rand() < 0.5 else cat.upper()
    if np.random.rand() < 0.05:
        cat_messy = cat_messy + "  "  # trailing whitespace

    date_str = date.strftime("%Y-%m-%d")
    if np.random.rand() < 0.10:
        date_str = date.strftime("%m/%d/%Y")  # inconsistent date format

    region_val = region if np.random.rand() > 0.02 else None  # missing values

    rows.append({
        "order_id": f"ORD-{100000+i}",
        "order_date": date_str,
        "category": cat_messy,
        "region": region_val,
        "quantity": qty,
        "unit_price": unit_price,
        "revenue": revenue,
    })

df = pd.DataFrame(rows)

# introduce ~3% exact duplicate rows
dupes = df.sample(frac=0.03, random_state=1)
df = pd.concat([df, dupes], ignore_index=True)

df.to_csv("/home/claude/retail-dashboard/raw_sales_data.csv", index=False)
print(f"Generated {len(df)} raw rows -> raw_sales_data.csv")
