"""
Loads clean_sales_data.csv into SQLite and runs SQL queries to analyze
revenue trends, seasonality, and category performance.
"""
import sqlite3
import pandas as pd

df = pd.read_csv("/home/claude/retail-dashboard/clean_sales_data.csv")
conn = sqlite3.connect(":memory:")
df.to_sql("sales", conn, index=False, if_exists="replace")

queries = {
"Revenue by category (all-time)": """
    SELECT category, ROUND(SUM(revenue),2) AS total_revenue, COUNT(*) AS orders
    FROM sales GROUP BY category ORDER BY total_revenue DESC;
""",
"Revenue by quarter and year": """
    SELECT year, quarter, ROUND(SUM(revenue),2) AS total_revenue
    FROM sales GROUP BY year, quarter ORDER BY year, quarter;
""",
"Q4 vs other quarters revenue lift": """
    SELECT
      ROUND(AVG(CASE WHEN quarter = 4 THEN revenue END),2) AS avg_q4_order,
      ROUND(AVG(CASE WHEN quarter != 4 THEN revenue END),2) AS avg_other_order
    FROM sales;
""",
"Top category by region": """
    SELECT region, category, ROUND(SUM(revenue),2) AS total_revenue
    FROM sales
    GROUP BY region, category
    ORDER BY region, total_revenue DESC;
"""
}

with open("/home/claude/retail-dashboard/sql_analysis_results.txt", "w") as f:
    for title, q in queries.items():
        result = pd.read_sql(q, conn)
        f.write(f"=== {title} ===\n")
        f.write(result.to_string(index=False))
        f.write("\n\n")
        print(f"=== {title} ===")
        print(result.to_string(index=False))
        print()

# Compute the actual Q4 lift % for the README/resume claim
q4 = pd.read_sql("SELECT SUM(revenue) AS r FROM sales WHERE quarter=4", conn).iloc[0,0]
other_avg_quarterly = pd.read_sql("SELECT SUM(revenue) AS r FROM sales WHERE quarter!=4", conn).iloc[0,0] / 3
lift_pct = round((q4 - other_avg_quarterly) / other_avg_quarterly * 100, 1)
print(f"\nActual Q4 revenue lift vs avg other quarter: {lift_pct}%")
