USE ecommerce_db;

SELECT COUNT(*) AS total_rows
FROM ecommerce_sales;

USE ecommerce_db;
SELECT 
    ROUND(SUM(revenue), 2) AS total_revenue
FROM ecommerce_sales;
SELECT 
    COUNT(DISTINCT order_id) AS total_orders
FROM ecommerce_sales;
SELECT 
    SUM(units_sold) AS total_units_sold
FROM ecommerce_sales;
SELECT 
    ROUND(
        SUM(revenue) / COUNT(DISTINCT order_id),
        2
    ) AS average_order_value
FROM ecommerce_sales;
SELECT
    category,
    ROUND(SUM(revenue), 2) AS total_revenue,
    SUM(units_sold) AS total_units_sold
FROM ecommerce_sales
GROUP BY category
ORDER BY total_revenue DESC;
SELECT
    zone,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM ecommerce_sales
GROUP BY zone
ORDER BY total_revenue DESC;
SELECT
    state,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM ecommerce_sales
GROUP BY state
ORDER BY total_revenue DESC
LIMIT 10;
SELECT
    brand_type,
    ROUND(SUM(revenue), 2) AS total_revenue,
    SUM(units_sold) AS total_units_sold
FROM ecommerce_sales
GROUP BY brand_type
ORDER BY total_revenue DESC;
SELECT
    customer_gender,
    ROUND(SUM(revenue), 2) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders
FROM ecommerce_sales
GROUP BY customer_gender
ORDER BY total_revenue DESC;
SELECT
    sales_event,
    ROUND(SUM(revenue), 2) AS total_revenue,
    SUM(units_sold) AS total_units_sold
FROM ecommerce_sales
GROUP BY sales_event
ORDER BY total_revenue DESC;
SELECT
    YEAR(order_date) AS year,
    MONTH(order_date) AS month,
    ROUND(SUM(revenue), 2) AS monthly_revenue
FROM ecommerce_sales
GROUP BY
    YEAR(order_date),
    MONTH(order_date)
ORDER BY
    year,
    month;
SELECT
    YEAR(order_date) AS year,
    ROUND(SUM(revenue), 2) AS yearly_revenue
FROM ecommerce_sales
GROUP BY YEAR(order_date)
ORDER BY year;
SELECT
    category,
    zone,
    ROUND(SUM(revenue), 2) AS total_revenue,
    SUM(units_sold) AS total_units_sold
FROM ecommerce_sales
GROUP BY
    category,
    zone
ORDER BY total_revenue DESC;
SELECT
    category,
    ROUND(AVG(discount_percent), 2) AS average_discount
FROM ecommerce_sales
GROUP BY category
ORDER BY average_discount DESC;
SELECT
    order_id,
    category,
    state,
    revenue
FROM ecommerce_sales
WHERE revenue > (
    SELECT AVG(revenue)
    FROM ecommerce_sales
)
ORDER BY revenue DESC;
WITH state_revenue AS (
    SELECT
        zone,
        state,
        SUM(revenue) AS total_revenue,
        DENSE_RANK() OVER (
            PARTITION BY zone
            ORDER BY SUM(revenue) DESC
        ) AS revenue_rank
    FROM ecommerce_sales
    GROUP BY zone, state
)

SELECT
    zone,
    state,
    ROUND(total_revenue, 2) AS total_revenue,
    revenue_rank
FROM state_revenue
WHERE revenue_rank <= 5
ORDER BY zone, revenue_rank;