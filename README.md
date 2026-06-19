# 📊 Retail Sales Performance Analytics Dashboard

End-to-end data analytics project: raw data → cleaning → SQL database → business insights → interactive dashboard → simple forecasting.

## 🧩 Problem Statement
A retail business has sales transaction data spread across regions, categories, and customer segments, but no clear visibility into revenue trends, top-performing products, or future sales direction. This project builds a complete pipeline to clean the data, store it in a structured database, extract business KPIs using SQL, and present insights through an interactive dashboard.

## 🛠️ Tools & Tech Stack
- **Python (Pandas, NumPy)** — data generation, cleaning, analysis
- **SQL (SQLite)** — data storage, business queries (CTEs, window functions, joins)
- **Matplotlib** — static charts for reports
- **Streamlit + Plotly** — interactive dashboard
- **Simple linear regression** — sales forecasting

## 📁 Project Structure
```
retail-sales-analytics/
├── README.md
├── requirements.txt
├── data/
│   ├── raw_sales_data.csv          # messy/raw data
│   ├── cleaned_sales_data.csv      # cleaned data
│   └── retail_sales.db             # SQLite database
├── scripts/
│   ├── 01_generate_raw_data.py     # simulates raw POS export
│   ├── 02_data_cleaning.py         # cleaning pipeline
│   ├── 03_load_to_sql.py           # loads data into SQLite
│   └── 04_analysis_and_forecast.py # KPIs, charts, forecast
├── sql/
│   └── queries.sql                 # 10 business queries (CTEs, window functions)
└── dashboard/
    ├── app.py                      # Streamlit dashboard
    └── *.png                       # exported chart images
```

## 🔑 Key Insights
- **Total Revenue:** ₹4.14 crore across 5,970 orders
- **Average Order Value:** ₹6,945
- **Top Category:** Electronics drives the highest revenue share
- **Top Region:** Bangalore leads in total revenue
- **Pareto Insight:** Just 9 products (36% of the catalog) generate ~80% of total revenue — a clear inventory/marketing prioritization signal
- **Forecast:** Linear trend model projects steady month-on-month revenue growth for the next quarter

## 🚀 How to Run

1. Clone the repo and install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the pipeline in order:
```bash
cd scripts
python 01_generate_raw_data.py
python 02_data_cleaning.py
python 03_load_to_sql.py
python 04_analysis_and_forecast.py
```

3. Launch the interactive dashboard:
```bash
cd ../dashboard
streamlit run app.py
```

4. Explore SQL queries directly:
```bash
sqlite3 data/retail_sales.db
.read sql/queries.sql
```

## 📈 Dashboard Preview
![Overview](dashboard/screenshot_1_overview.png)
![Segments](dashboard/screenshot_2_segments.png)
![Region](dashboard/screenshot_3_region.png)

## 💡 What This Project Demonstrates
- Handling messy, real-world data (duplicates, missing values, inconsistent formatting)
- Writing efficient SQL with CTEs, window functions, and aggregate analysis
- Translating raw numbers into actionable business insights
- Building a forecasting model from scratch without heavy ML dependencies
- Creating a stakeholder-friendly interactive dashboard

## 👤 Author
Anish Tupe — Aspiring Data Analyst | Pune
https://www.linkedin.com/in/anish-tupe-08ba14341 | anishtupe2815@gmail.com
