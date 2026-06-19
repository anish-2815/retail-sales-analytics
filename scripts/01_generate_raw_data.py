"""
Step 1: Generate raw sales data (simulates messy real-world export from a POS/ERP system)
Run this first: python 01_generate_raw_data.py
Output: data/raw_sales_data.csv
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

# ---- Master lists (Indian retail context) ----
categories = {
    "Electronics": ["Smartphone", "Earbuds", "Smartwatch", "Power Bank", "Bluetooth Speaker"],
    "Fashion": ["T-Shirt", "Jeans", "Kurti", "Sneakers", "Jacket"],
    "Home & Kitchen": ["Mixer Grinder", "Non-stick Pan", "LED Bulb", "Water Bottle", "Bedsheet"],
    "Beauty": ["Face Wash", "Shampoo", "Lipstick", "Sunscreen", "Hair Oil"],
    "Groceries": ["Atta 5kg", "Rice 10kg", "Cooking Oil 1L", "Tea Powder", "Biscuits Pack"]
}

regions = ["Pune", "Mumbai", "Nagpur", "Nashik", "Bangalore", "Delhi", "Hyderabad"]
payment_modes = ["UPI", "Credit Card", "Debit Card", "Cash on Delivery", "Net Banking"]
customer_segments = ["New", "Regular", "Premium"]

n_records = 6000
n_customers = 1200
n_products_per_cat = {cat: len(items) for cat, items in categories.items()}

# Generate customer IDs with repeat purchases (realistic)
customer_ids = [f"CUST{str(i).zfill(5)}" for i in range(1, n_customers + 1)]

start_date = datetime(2024, 1, 1)
end_date = datetime(2025, 12, 31)
date_range_days = (end_date - start_date).days

rows = []
for i in range(n_records):
    cat = random.choice(list(categories.keys()))
    product = random.choice(categories[cat])

    # base price per category (with some variation)
    base_price_map = {
        "Electronics": (800, 25000),
        "Fashion": (300, 3500),
        "Home & Kitchen": (200, 6000),
        "Beauty": (100, 1500),
        "Groceries": (50, 800)
    }
    low, high = base_price_map[cat]
    unit_price = round(random.uniform(low, high), 2)
    quantity = random.choices([1, 2, 3, 4, 5], weights=[50, 25, 12, 8, 5])[0]

    order_date = start_date + timedelta(days=random.randint(0, date_range_days))

    region = random.choice(regions)
    payment = random.choice(payment_modes)
    segment = random.choices(customer_segments, weights=[40, 45, 15])[0]
    customer = random.choice(customer_ids)

    discount_pct = random.choices([0, 5, 10, 15, 20, 30], weights=[40, 20, 15, 10, 10, 5])[0]
    discount_amt = round((discount_pct / 100) * unit_price * quantity, 2)
    revenue = round(unit_price * quantity - discount_amt, 2)

    row = {
        "Order_ID": f"ORD{100000+i}",
        "Order_Date": order_date.strftime("%Y-%m-%d"),
        "Customer_ID": customer,
        "Customer_Segment": segment,
        "Region": region,
        "Category": cat,
        "Product": product,
        "Unit_Price": unit_price,
        "Quantity": quantity,
        "Discount_Pct": discount_pct,
        "Discount_Amount": discount_amt,
        "Revenue": revenue,
        "Payment_Mode": payment
    }
    rows.append(row)

df = pd.DataFrame(rows)

# ---- Inject realistic messiness so cleaning script has real work to do ----

# 1. Duplicate rows (~2%)
dupes = df.sample(frac=0.02, random_state=1)
df = pd.concat([df, dupes], ignore_index=True)

# 2. Missing values in a few columns (~3-4%)
for col in ["Region", "Payment_Mode", "Discount_Pct"]:
    idx = df.sample(frac=0.03, random_state=2).index
    df.loc[idx, col] = np.nan

# 3. Inconsistent text casing/spacing in Region and Category (real-world mess)
def mess_text(val):
    if pd.isna(val):
        return val
    choice = random.random()
    if choice < 0.15:
        return val.upper()
    elif choice < 0.3:
        return val.lower()
    elif choice < 0.4:
        return f" {val} "
    return val

df["Region"] = df["Region"].apply(mess_text)
df["Category"] = df["Category"].apply(mess_text)

# 4. A few negative/incorrect quantities (data entry errors)
err_idx = df.sample(frac=0.005, random_state=3).index
df.loc[err_idx, "Quantity"] = -1

# Shuffle rows
df = df.sample(frac=1, random_state=4).reset_index(drop=True)

df.to_csv("../data/raw_sales_data.csv", index=False)
print(f"Generated {len(df)} raw records -> data/raw_sales_data.csv")
print(df.head())
