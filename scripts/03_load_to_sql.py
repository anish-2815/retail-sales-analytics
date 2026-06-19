"""
Step 3: Load cleaned data into a SQLite database
Run: python 03_load_to_sql.py
Output: data/retail_sales.db
"""

import pandas as pd
import sqlite3

df = pd.read_csv("../data/cleaned_sales_data.csv", parse_dates=["Order_Date"])

conn = sqlite3.connect("../data/retail_sales.db")
df.to_sql("sales", conn, if_exists="replace", index=False)

print(f"Loaded {len(df)} rows into 'sales' table inside retail_sales.db")

# Quick check
cur = conn.cursor()
cur.execute("SELECT COUNT(*) FROM sales")
print("Row count in DB:", cur.fetchone()[0])

conn.close()
