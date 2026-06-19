"""
Step 2: Clean the raw sales data
Run: python 02_data_cleaning.py
Input: data/raw_sales_data.csv
Output: data/cleaned_sales_data.csv
"""

import pandas as pd
import numpy as np

df = pd.read_csv("../data/raw_sales_data.csv")
print(f"Raw data shape: {df.shape}")

# 1. Remove exact duplicate rows
before = len(df)
df = df.drop_duplicates()
print(f"Removed {before - len(df)} duplicate rows")

# 2. Clean text columns - strip whitespace, fix casing
text_cols = ["Region", "Category", "Product", "Payment_Mode", "Customer_Segment"]
for col in text_cols:
    df[col] = df[col].astype(str).str.strip().str.title()
    df[col] = df[col].replace("Nan", np.nan)

# 3. Handle missing values
# Region & Payment_Mode -> fill with mode (most frequent value)
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Payment_Mode"] = df["Payment_Mode"].fillna(df["Payment_Mode"].mode()[0])

# Discount_Pct -> missing means likely no discount applied
df["Discount_Pct"] = df["Discount_Pct"].fillna(0)

# 4. Fix invalid quantity (negative or zero -> drop those rows, they're data entry errors)
before = len(df)
df = df[df["Quantity"] > 0]
print(f"Removed {before - len(df)} rows with invalid quantity")

# 5. Convert date column to proper datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# 6. Add useful derived columns for analysis
df["Year"] = df["Order_Date"].dt.year
df["Month"] = df["Order_Date"].dt.month
df["Month_Name"] = df["Order_Date"].dt.strftime("%b")
df["Quarter"] = df["Order_Date"].dt.quarter
df["Day_of_Week"] = df["Order_Date"].dt.day_name()

# 7. Recalculate revenue to ensure consistency (sanity check / fix any mismatch)
df["Revenue"] = (df["Unit_Price"] * df["Quantity"]) - df["Discount_Amount"]
df["Revenue"] = df["Revenue"].round(2)

# 8. Final sanity checks
df = df.dropna(subset=["Revenue", "Order_Date", "Customer_ID"])

print(f"Cleaned data shape: {df.shape}")
print(f"\nMissing values per column:\n{df.isnull().sum()}")
print(f"\nData types:\n{df.dtypes}")

df.to_csv("../data/cleaned_sales_data.csv", index=False)
print("\nSaved cleaned data -> data/cleaned_sales_data.csv")
