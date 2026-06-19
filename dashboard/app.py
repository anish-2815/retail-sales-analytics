"""
Interactive Streamlit Dashboard
Run: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

st.set_page_config(page_title="Retail Sales Analytics Dashboard", layout="wide")

@st.cache_data
def load_data():
    conn = sqlite3.connect("../data/retail_sales.db")
    df = pd.read_sql("SELECT * FROM sales", conn, parse_dates=["Order_Date"])
    conn.close()
    return df

df = load_data()

st.title("📊 Retail Sales Performance Dashboard")
st.caption("End-to-end analytics project: Python (cleaning) → SQL (storage/queries) → Streamlit (visualization)")

# ---------------- Sidebar filters ----------------
st.sidebar.header("Filters")
regions = st.sidebar.multiselect("Region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
categories = st.sidebar.multiselect("Category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique()))
years = st.sidebar.multiselect("Year", sorted(df["Year"].unique()), default=sorted(df["Year"].unique()))

filtered = df[
    df["Region"].isin(regions) &
    df["Category"].isin(categories) &
    df["Year"].isin(years)
]

# ---------------- KPI row ----------------
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"₹{filtered['Revenue'].sum():,.0f}")
col2.metric("Total Orders", f"{filtered['Order_ID'].nunique():,}")
aov = filtered["Revenue"].sum() / filtered["Order_ID"].nunique() if filtered["Order_ID"].nunique() else 0
col3.metric("Avg Order Value", f"₹{aov:,.0f}")
col4.metric("Unique Customers", f"{filtered['Customer_ID'].nunique():,}")

st.divider()

# ---------------- Charts ----------------
c1, c2 = st.columns(2)

with c1:
    monthly = filtered.groupby(filtered["Order_Date"].dt.to_period("M").astype(str))["Revenue"].sum().reset_index()
    monthly.columns = ["Month", "Revenue"]
    fig1 = px.line(monthly, x="Month", y="Revenue", markers=True, title="Monthly Revenue Trend")
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    cat_rev = filtered.groupby("Category")["Revenue"].sum().sort_values(ascending=False).reset_index()
    fig2 = px.bar(cat_rev, x="Category", y="Revenue", title="Revenue by Category", color="Category")
    st.plotly_chart(fig2, use_container_width=True)

c3, c4 = st.columns(2)

with c3:
    region_rev = filtered.groupby("Region")["Revenue"].sum().sort_values(ascending=False).reset_index()
    fig3 = px.bar(region_rev, x="Region", y="Revenue", title="Revenue by Region", color="Region")
    st.plotly_chart(fig3, use_container_width=True)

with c4:
    top_products = filtered.groupby("Product")["Revenue"].sum().sort_values(ascending=False).head(10).reset_index()
    fig4 = px.bar(top_products, x="Revenue", y="Product", orientation="h", title="Top 10 Products by Revenue")
    fig4.update_yaxes(autorange="reversed")
    st.plotly_chart(fig4, use_container_width=True)

st.divider()

# ---------------- Customer segment + payment mode ----------------
c5, c6 = st.columns(2)

with c5:
    seg_rev = filtered.groupby("Customer_Segment")["Revenue"].sum().reset_index()
    fig5 = px.pie(seg_rev, names="Customer_Segment", values="Revenue", title="Revenue Share by Customer Segment")
    st.plotly_chart(fig5, use_container_width=True)

with c6:
    pay_rev = filtered.groupby("Payment_Mode")["Revenue"].sum().sort_values(ascending=False).reset_index()
    fig6 = px.bar(pay_rev, x="Payment_Mode", y="Revenue", title="Revenue by Payment Mode", color="Payment_Mode")
    st.plotly_chart(fig6, use_container_width=True)

st.divider()
st.subheader("Raw Data Preview")
st.dataframe(filtered.head(100), use_container_width=True)
