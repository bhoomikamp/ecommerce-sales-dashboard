-- ============================================================
-- E-Commerce Sales Performance — SQL Analysis Queries
-- Author  : Rahul Sharma
-- DB      : MySQL / PostgreSQL compatible
-- Table   : ecommerce_sales
-- ============================================================

-- ─────────────────────────────────────────────
-- SETUP: Create & Load Table
-- ─────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS ecommerce_sales (
    order_id       VARCHAR(10)    PRIMARY KEY,
    customer_id    VARCHAR(10),
    order_date     DATE,
    category       VARCHAR(50),
    product        VARCHAR(100),
    region         VARCHAR(20),
    quantity       INT,
    unit_price     DECIMAL(10,2),
    discount_pct   INT,
    discount_amt   DECIMAL(10,2),
    revenue        DECIMAL(10,2),
    payment_method VARCHAR(30),
    order_status   VARCHAR(20)
);

-- LOAD CSV (MySQL example):
-- LOAD DATA INFILE '/path/to/ecommerce_sales.csv'
-- INTO TABLE ecommerce_sales
-- FIELDS TERMINATED BY ',' IGNORE 1 ROWS;


-- ─────────────────────────────────────────────
-- Q1: Total Revenue, Orders & Avg Order Value
-- ─────────────────────────────────────────────
SELECT
    COUNT(*)                                 AS total_orders,
    SUM(CASE WHEN order_status = 'Delivered' THEN revenue ELSE 0 END) AS total_revenue,
    ROUND(AVG(CASE WHEN order_status = 'Delivered' THEN revenue END), 2) AS avg_order_value,
    SUM(CASE WHEN order_status = 'Delivered' THEN quantity ELSE 0 END)   AS total_units_sold
FROM ecommerce_sales;


-- ─────────────────────────────────────────────
-- Q2: Revenue by Category (Delivered only)
-- ─────────────────────────────────────────────
SELECT
    category,
    COUNT(*)                         AS total_orders,
    SUM(quantity)                    AS units_sold,
    ROUND(SUM(revenue), 2)           AS total_revenue,
    ROUND(AVG(revenue), 2)           AS avg_order_value,
    ROUND(SUM(revenue) * 100.0 /
        SUM(SUM(revenue)) OVER (), 2) AS revenue_pct
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY category
ORDER BY total_revenue DESC;


-- ─────────────────────────────────────────────
-- Q3: Monthly Revenue Trend
-- ─────────────────────────────────────────────
SELECT
    YEAR(order_date)                             AS year,
    MONTH(order_date)                            AS month,
    DATE_FORMAT(order_date, '%b %Y')             AS month_label,
    COUNT(*)                                     AS orders,
    ROUND(SUM(revenue), 2)                       AS monthly_revenue
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY YEAR(order_date), MONTH(order_date), DATE_FORMAT(order_date, '%b %Y')
ORDER BY year, month;


-- ─────────────────────────────────────────────
-- Q4: Revenue by Region
-- ─────────────────────────────────────────────
SELECT
    region,
    COUNT(*)               AS total_orders,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(AVG(revenue), 2) AS avg_order_value
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY region
ORDER BY total_revenue DESC;


-- ─────────────────────────────────────────────
-- Q5: Top 10 Products by Revenue
-- ─────────────────────────────────────────────
SELECT
    product,
    category,
    COUNT(*)               AS times_ordered,
    SUM(quantity)          AS units_sold,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY product, category
ORDER BY total_revenue DESC
LIMIT 10;


-- ─────────────────────────────────────────────
-- Q6: Order Status Breakdown
-- ─────────────────────────────────────────────
SELECT
    order_status,
    COUNT(*)                                    AS order_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS percentage
FROM ecommerce_sales
GROUP BY order_status
ORDER BY order_count DESC;


-- ─────────────────────────────────────────────
-- Q7: Quarterly Revenue YoY Comparison
-- ─────────────────────────────────────────────
SELECT
    YEAR(order_date)    AS year,
    QUARTER(order_date) AS quarter,
    COUNT(*)            AS orders,
    ROUND(SUM(revenue), 2) AS quarterly_revenue
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY YEAR(order_date), QUARTER(order_date)
ORDER BY year, quarter;


-- ─────────────────────────────────────────────
-- Q8: Payment Method Preference
-- ─────────────────────────────────────────────
SELECT
    payment_method,
    COUNT(*)                                          AS usage_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS usage_pct,
    ROUND(SUM(revenue), 2)                            AS total_revenue
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY payment_method
ORDER BY usage_count DESC;


-- ─────────────────────────────────────────────
-- Q9: Discount Impact on Revenue
-- ─────────────────────────────────────────────
SELECT
    discount_pct,
    COUNT(*)               AS orders,
    ROUND(AVG(revenue), 2) AS avg_revenue,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY discount_pct
ORDER BY discount_pct;


-- ─────────────────────────────────────────────
-- Q10: High-Value Customers (Top 10 by Spend)
-- ─────────────────────────────────────────────
SELECT
    customer_id,
    COUNT(DISTINCT order_id)  AS total_orders,
    ROUND(SUM(revenue), 2)    AS total_spend,
    ROUND(AVG(revenue), 2)    AS avg_order_value
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY customer_id
ORDER BY total_spend DESC
LIMIT 10;


-- ─────────────────────────────────────────────
-- Q11: Category × Region Revenue Matrix
-- ─────────────────────────────────────────────
SELECT
    category,
    region,
    ROUND(SUM(revenue), 2) AS revenue
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY category, region
ORDER BY category, revenue DESC;


-- ─────────────────────────────────────────────
-- Q12: Repeat Customers vs One-Time Buyers
-- ─────────────────────────────────────────────
WITH customer_orders AS (
    SELECT customer_id, COUNT(DISTINCT order_id) AS order_count
    FROM ecommerce_sales
    WHERE order_status = 'Delivered'
    GROUP BY customer_id
)
SELECT
    CASE WHEN order_count = 1 THEN 'One-Time Buyer'
         WHEN order_count BETWEEN 2 AND 3 THEN 'Repeat Buyer (2-3x)'
         ELSE 'Loyal Buyer (4x+)'
    END AS customer_segment,
    COUNT(*) AS customer_count
FROM customer_orders
GROUP BY customer_segment
ORDER BY customer_count DESC;
