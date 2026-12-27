-- Week 2 Internship Task: SQL Sales Analysis
-- Database: SQLite (also easy to adapt for MySQL)
-- Table: sales
-- Dataset: 200 sales records

-- 1. Inspect the data
SELECT * FROM sales LIMIT 10;

-- 2. Overall sales summary
SELECT
    COUNT(order_id) AS total_orders,
    COUNT(DISTINCT customer_name) AS unique_customers,
    SUM(total_price) AS total_revenue,
    ROUND(AVG(total_price), 2) AS average_order_value
FROM sales;

-- 3. Top 10 customers by total spending
SELECT
    customer_name,
    COUNT(order_id) AS total_orders,
    SUM(total_price) AS total_spent
FROM sales
GROUP BY customer_name
ORDER BY total_spent DESC
LIMIT 10;

-- 4. Average order value for each customer
SELECT
    customer_name,
    COUNT(order_id) AS total_orders,
    ROUND(AVG(total_price), 2) AS average_order_value,
    SUM(total_price) AS total_spent
FROM sales
GROUP BY customer_name
ORDER BY average_order_value DESC, customer_name;

-- 5. Sales performance by category
SELECT
    category,
    COUNT(order_id) AS total_orders,
    SUM(quantity) AS units_sold,
    SUM(total_price) AS total_revenue,
    ROUND(AVG(total_price), 2) AS average_order_value
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;

-- 6. Sales performance by region
SELECT
    region,
    COUNT(order_id) AS total_orders,
    SUM(total_price) AS total_revenue,
    ROUND(AVG(total_price), 2) AS average_order_value
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;

-- Metric definition:
-- Average Order Value (AOV) = Total Revenue / Number of Orders.
-- Here, each row represents one order, so AVG(total_price) calculates AOV.
