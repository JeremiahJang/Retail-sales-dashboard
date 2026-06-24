"""
Cleans raw_sales_data.csv:
 - standardizes category text (case, whitespace)
 - parses inconsistent date formats
 - removes exact duplicate orders
 - fills/flags missing region values
 - saves clean_sales_data.csv for SQL/analysis steps
"""
import pandas as pd

df = pd.read_csv("/home/claude/retail-dashboard/raw_sales_data.csv")
print("Raw rows:", len(df))
print("Duplicate rows:", df.duplicated().sum())
print("Missing region:", df["region"].isna().sum())
print("Unique raw category values:", df["category"].unique())

# 1. Standardize category text
df["category"] = df["category"].str.strip().str.title()
df["category"] = df["category"].replace({"Home & Garden": "Home & Garden"})  # ensure consistent casing kept

# 2. Parse mixed date formats (YYYY-MM-DD and MM/DD/YYYY)
def parse_date(val):
    for fmt in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return pd.to_datetime(val, format=fmt)
        except (ValueError, TypeError):
            continue
    return pd.NaT

df["order_date"] = df["order_date"].apply(parse_date)

# 3. Drop exact duplicate orders (same order_id = duplicate row)
before = len(df)
df = df.drop_duplicates(subset=["order_id"], keep="first")
print(f"Removed {before - len(df)} duplicate order rows")

# 4. Handle missing region — flag as 'Unknown' rather than silently dropping
df["region"] = df["region"].fillna("Unknown")

# 5. Basic sanity checks
df = df[df["quantity"] > 0]
df = df[df["revenue"] > 0]
df = df.dropna(subset=["order_date"])

df["year"] = df["order_date"].dt.year
df["month"] = df["order_date"].dt.month
df["quarter"] = df["order_date"].dt.quarter

df.to_csv("/home/claude/retail-dashboard/clean_sales_data.csv", index=False)
print("\nClean rows:", len(df))
print("Final category values:", sorted(df["category"].unique()))
print("Saved -> clean_sales_data.csv")
