-- ============================================================
-- Retail Sales Analytics - SQL Queries
-- Run against data/retail_sales.db (SQLite)
-- Table: sales
-- ============================================================

-- 1. MONTHLY REVENUE TREND
-- Shows revenue and order count by month-year
SELECT
    Year,
    Month_Name,
    Month,
    ROUND(SUM(Revenue), 2) AS Total_Revenue,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    ROUND(SUM(Revenue) * 1.0 / COUNT(DISTINCT Order_ID), 2) AS Avg_Order_Value
FROM sales
GROUP BY Year, Month
ORDER BY Year, Month;


-- 2. TOP 10 BEST-SELLING PRODUCTS BY REVENUE
SELECT
    Product,
    Category,
    SUM(Quantity) AS Units_Sold,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM sales
GROUP BY Product, Category
ORDER BY Total_Revenue DESC
LIMIT 10;


-- 3. REGION-WISE PERFORMANCE
SELECT
    Region,
    COUNT(DISTINCT Order_ID) AS Orders,
    ROUND(SUM(Revenue), 2) AS Revenue,
    ROUND(AVG(Revenue), 2) AS Avg_Order_Value
FROM sales
GROUP BY Region
ORDER BY Revenue DESC;


-- 4. YEAR-OVER-YEAR (YoY) GROWTH BY CATEGORY
-- Uses CTE + window function (LAG) — common interview question
WITH yearly_cat_revenue AS (
    SELECT
        Category,
        Year,
        SUM(Revenue) AS Revenue
    FROM sales
    GROUP BY Category, Year
)
SELECT
    Category,
    Year,
    Revenue,
    LAG(Revenue) OVER (PARTITION BY Category ORDER BY Year) AS Prev_Year_Revenue,
    ROUND(
        (Revenue - LAG(Revenue) OVER (PARTITION BY Category ORDER BY Year)) * 100.0
        / LAG(Revenue) OVER (PARTITION BY Category ORDER BY Year), 2
    ) AS YoY_Growth_Pct
FROM yearly_cat_revenue
ORDER BY Category, Year;


-- 5. CUSTOMER SEGMENTATION - RFM-STYLE ANALYSIS
-- Recency, Frequency, Monetary per customer
WITH customer_stats AS (
    SELECT
        Customer_ID,
        Customer_Segment,
        MAX(Order_Date) AS Last_Order_Date,
        COUNT(DISTINCT Order_ID) AS Frequency,
        ROUND(SUM(Revenue), 2) AS Monetary
    FROM sales
    GROUP BY Customer_ID, Customer_Segment
)
SELECT
    Customer_ID,
    Customer_Segment,
    Last_Order_Date,
    Frequency,
    Monetary,
    CASE
        WHEN Monetary > 50000 THEN 'High Value'
        WHEN Monetary BETWEEN 15000 AND 50000 THEN 'Mid Value'
        ELSE 'Low Value'
    END AS Value_Tier
FROM customer_stats
ORDER BY Monetary DESC
LIMIT 20;


-- 6. PARETO ANALYSIS - DOES TOP 20% OF PRODUCTS DRIVE 80% OF REVENUE?
-- Uses window function for running/cumulative percentage
WITH product_revenue AS (
    SELECT
        Product,
        SUM(Revenue) AS Revenue
    FROM sales
    GROUP BY Product
),
ranked AS (
    SELECT
        Product,
        Revenue,
        SUM(Revenue) OVER (ORDER BY Revenue DESC) AS Running_Total,
        SUM(Revenue) OVER () AS Grand_Total
    FROM product_revenue
)
SELECT
    Product,
    Revenue,
    ROUND(Running_Total * 100.0 / Grand_Total, 2) AS Cumulative_Pct
FROM ranked
ORDER BY Revenue DESC;


-- 7. PAYMENT MODE PREFERENCE BY REGION
SELECT
    Region,
    Payment_Mode,
    COUNT(*) AS Order_Count,
    ROUND(SUM(Revenue), 2) AS Revenue
FROM sales
GROUP BY Region, Payment_Mode
ORDER BY Region, Order_Count DESC;


-- 8. DAY OF WEEK SALES PATTERN (when do customers buy most?)
SELECT
    Day_of_Week,
    COUNT(DISTINCT Order_ID) AS Orders,
    ROUND(SUM(Revenue), 2) AS Revenue,
    ROUND(AVG(Revenue), 2) AS Avg_Order_Value
FROM sales
GROUP BY Day_of_Week
ORDER BY Revenue DESC;


-- 9. DISCOUNT IMPACT ANALYSIS
-- Does higher discount actually drive more quantity sold?
SELECT
    Discount_Pct,
    COUNT(*) AS Order_Count,
    ROUND(AVG(Quantity), 2) AS Avg_Quantity,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM sales
GROUP BY Discount_Pct
ORDER BY Discount_Pct;


-- 10. CUSTOMER SEGMENT CONTRIBUTION TO REVENUE
SELECT
    Customer_Segment,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers,
    COUNT(DISTINCT Order_ID) AS Orders,
    ROUND(SUM(Revenue), 2) AS Revenue,
    ROUND(SUM(Revenue) * 100.0 / (SELECT SUM(Revenue) FROM sales), 2) AS Pct_Of_Total_Revenue
FROM sales
GROUP BY Customer_Segment
ORDER BY Revenue DESC;
