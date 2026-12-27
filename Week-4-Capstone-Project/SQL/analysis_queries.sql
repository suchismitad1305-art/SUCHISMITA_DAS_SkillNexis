-- Week 4 Capstone: Business Performance Analysis
-- SQLite-compatible queries. Table: sales_data

-- 1. Overall KPIs
SELECT ROUND(SUM(Sales),2) AS total_sales,
       ROUND(SUM(Profit),2) AS total_profit,
       ROUND(SUM(Profit)/SUM(Sales)*100,2) AS profit_margin_pct,
       ROUND(SUM("Units Sold"),0) AS units_sold
FROM sales_data;

-- 2. Sales and profit by segment
SELECT Segment, ROUND(SUM(Sales),2) AS sales,
       ROUND(SUM(Profit),2) AS profit,
       ROUND(SUM(Profit)/SUM(Sales)*100,2) AS profit_margin_pct
FROM sales_data GROUP BY Segment ORDER BY sales DESC;

-- 3. Country performance
SELECT Country, ROUND(SUM(Sales),2) AS sales,
       ROUND(SUM(Profit),2) AS profit
FROM sales_data GROUP BY Country ORDER BY sales DESC;

-- 4. Product performance
SELECT Product, ROUND(SUM(Sales),2) AS sales,
       ROUND(SUM(Profit),2) AS profit,
       ROUND(SUM("Units Sold"),0) AS units_sold
FROM sales_data GROUP BY Product ORDER BY sales DESC;

-- 5. Yearly trend
SELECT Year, ROUND(SUM(Sales),2) AS sales,
       ROUND(SUM(Profit),2) AS profit
FROM sales_data GROUP BY Year ORDER BY Year;

-- 6. Monthly trend
SELECT strftime('%Y-%m', Date) AS year_month,
       ROUND(SUM(Sales),2) AS sales,
       ROUND(SUM(Profit),2) AS profit
FROM sales_data GROUP BY strftime('%Y-%m', Date)
ORDER BY year_month;

-- 7. Discount band performance
SELECT "Discount Band", COUNT(*) AS records,
       ROUND(SUM(Sales),2) AS sales,
       ROUND(SUM(Profit),2) AS profit
FROM sales_data GROUP BY "Discount Band" ORDER BY sales DESC;

-- 8. Identify loss-making segments
SELECT Segment, ROUND(SUM(Sales),2) AS sales,
       ROUND(SUM(Profit),2) AS profit
FROM sales_data GROUP BY Segment
HAVING SUM(Profit) < 0 ORDER BY profit ASC;

-- 9. Data quality checks
SELECT COUNT(*) AS row_count,
       SUM(CASE WHEN "Discount Band"='Not Specified' THEN 1 ELSE 0 END) AS unspecified_discount_band
FROM sales_data;
