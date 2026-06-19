"""
Step 4: Analysis + Forecasting
Run: python 04_analysis_and_forecast.py
Generates KPI summary (printed) + saves charts as PNG + simple sales forecast
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("../data/cleaned_sales_data.csv", parse_dates=["Order_Date"])

# ============== KEY BUSINESS KPIs ==============
total_revenue = df["Revenue"].sum()
total_orders = df["Order_ID"].nunique()
avg_order_value = total_revenue / total_orders
unique_customers = df["Customer_ID"].nunique()

print("=" * 50)
print("KEY BUSINESS METRICS")
print("=" * 50)
print(f"Total Revenue        : Rs. {total_revenue:,.2f}")
print(f"Total Orders         : {total_orders:,}")
print(f"Avg Order Value (AOV) : Rs. {avg_order_value:,.2f}")
print(f"Unique Customers     : {unique_customers:,}")

# Top category
top_cat = df.groupby("Category")["Revenue"].sum().idxmax()
print(f"Top Category by Revenue : {top_cat}")

# Top region
top_region = df.groupby("Region")["Revenue"].sum().idxmax()
print(f"Top Region by Revenue   : {top_region}")

# Pareto check (80/20 rule)
prod_rev = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
prod_rev_cumpct = prod_rev.cumsum() / prod_rev.sum() * 100
n_products_for_80pct = (prod_rev_cumpct <= 80).sum() + 1
pct_products = round(n_products_for_80pct / len(prod_rev) * 100, 1)
print(f"\nPareto Insight: Top {n_products_for_80pct} products ({pct_products}% of all products) "
      f"drive ~80% of total revenue.")

# ============== CHARTS ==============
plt.style.use("seaborn-v0_8-whitegrid")

# Chart 1: Monthly Revenue Trend
monthly = df.groupby(df["Order_Date"].dt.to_period("M"))["Revenue"].sum()
plt.figure(figsize=(10, 5))
monthly.plot(kind="line", marker="o", color="#2E86AB")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig("../dashboard/monthly_revenue_trend.png", dpi=120)
plt.close()

# Chart 2: Revenue by Category
cat_rev = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
plt.figure(figsize=(8, 5))
cat_rev.plot(kind="bar", color="#A23B72")
plt.title("Revenue by Category")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("../dashboard/revenue_by_category.png", dpi=120)
plt.close()

# Chart 3: Revenue by Region
region_rev = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
plt.figure(figsize=(8, 5))
region_rev.plot(kind="bar", color="#F18F01")
plt.title("Revenue by Region")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("../dashboard/revenue_by_region.png", dpi=120)
plt.close()

print("\nCharts saved in dashboard/ folder.")

# ============== SIMPLE FORECASTING (3-month moving average + linear trend) ==============
monthly_df = monthly.reset_index()
monthly_df.columns = ["Month", "Revenue"]
monthly_df["t"] = range(1, len(monthly_df) + 1)

# Simple linear regression (no extra ML library needed)
x = monthly_df["t"].values
y = monthly_df["Revenue"].values
slope, intercept = np.polyfit(x, y, 1)

future_t = np.array([len(monthly_df) + i for i in range(1, 4)])
forecast = slope * future_t + intercept

print("\n" + "=" * 50)
print("SALES FORECAST (Next 3 Months - Linear Trend Model)")
print("=" * 50)
for i, val in enumerate(forecast, 1):
    print(f"Month +{i}: Rs. {val:,.2f}")

# Plot forecast
plt.figure(figsize=(10, 5))
plt.plot(monthly_df["t"], monthly_df["Revenue"], marker="o", label="Actual Revenue", color="#2E86AB")
plt.plot(future_t, forecast, marker="x", linestyle="--", label="Forecast", color="#C73E1D")
plt.title("Revenue Forecast - Next 3 Months")
plt.xlabel("Month Index")
plt.ylabel("Revenue (Rs.)")
plt.legend()
plt.tight_layout()
plt.savefig("../dashboard/revenue_forecast.png", dpi=120)
plt.close()

print("\nForecast chart saved -> dashboard/revenue_forecast.png")
print("\nDone. All KPIs, charts, and forecast generated.")
