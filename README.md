# Retail Sales Performance Dashboard

End-to-end analysis of 3 years (2022–2024) of retail transaction data — from messy raw data to a cleaned dataset, SQL-based analysis, and an interactive dashboard.

## Project Overview
This project simulates a real retail sales reporting workflow:
1. **Generate/ingest raw data** with realistic data-quality issues (inconsistent text casing, mixed date formats, duplicate orders, missing values)
2. **Clean and standardize** the dataset in Python/pandas
3. **Analyze** revenue trends, seasonality, and category performance using SQL (SQLite)
4. **Visualize** results in an interactive dashboard (Plotly)

> Note: the dataset (`raw_sales_data.csv`) is synthetically generated to mirror a real multi-year retail transactions dataset, since no live data source was available. The cleaning problems (duplicates, inconsistent formatting, missing values) are real and the analysis pipeline runs on them exactly as it would on a real dataset — swap in your own retail dataset (e.g. Kaggle's "Superstore" dataset) to reproduce with real-world data.

## Files
| File | Description |
|---|---|
| `01_generate_raw_data.py` | Generates the raw dataset (52,000+ rows) with intentional messiness |
| `02_clean_data.py` | Cleans category text, parses mixed date formats, removes duplicates, handles missing values |
| `03_sql_analysis.py` | Runs SQL queries (via SQLite) for revenue by category, quarter, and region |
| `04_build_dashboard.py` | Builds the interactive dashboard (`dashboard.html`) |
| `sql_analysis_results.txt` | Output of all SQL queries |
| `dashboard.html` | **Open this in a browser** — interactive dashboard |

## Key Findings
- **Electronics and Furniture** drove the most revenue (~$5.6M and ~$4.5M respectively) despite Apparel and Groceries having similar order counts — average order value is the difference
- **Q4 revenue ran about 10% higher** than the average of other quarters, concentrated in Electronics and Toys (holiday shopping pattern)
- Revenue was evenly distributed across Northeast, Midwest, South, and West regions, suggesting no single region is over- or under-served

## Data Cleaning Highlights
The raw data included 36 inconsistent variants of just 6 real categories (e.g. `"Electronics"`, `"ELECTRONICS  "`, `"electronics"`), 1,560 duplicate order rows, and ~1,000 missing region values — all resolved in `02_clean_data.py`.

## Tools Used
Python (pandas, numpy) · SQL (SQLite) · Plotly (interactive dashboard)

## How to Run
```bash
pip install pandas numpy plotly
python 01_generate_raw_data.py
python 02_clean_data.py
python 03_sql_analysis.py
python 04_build_dashboard.py
# open dashboard.html in your browser
```
