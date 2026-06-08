-- Sales Analysis Queries
-- ======================

-- 1. Total Revenue by Region and Year
SELECT 
    region,
    EXTRACT(YEAR FROM transaction_date) AS year,
    SUM(total_amount) AS total_revenue,
    COUNT(order_id) AS order_count,
    AVG(total_amount) AS avg_order_value,
    MAX(total_amount) AS max_order_value
FROM sales
GROUP BY region, EXTRACT(YEAR FROM transaction_date)
ORDER BY year DESC, total_revenue DESC;

-- 2. Product Category Performance
SELECT 
    p.category,
    COUNT(s.order_id) AS orders,
    SUM(s.quantity) AS total_units_sold,
    SUM(s.total_amount) AS total_revenue,
    ROUND(AVG(s.total_amount), 2) AS avg_order_value,
    ROUND(SUM(s.total_amount) * 100.0 / (SELECT SUM(total_amount) FROM sales), 2) AS revenue_percentage
FROM sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;

-- 3. Customer Segmentation Analysis
SELECT 
    segment,
    COUNT(DISTINCT customer_id) AS customer_count,
    ROUND(AVG(annual_spend), 2) AS avg_annual_spend,
    SUM(annual_spend) AS total_spend,
    ROUND(SUM(annual_spend) * 100.0 / (SELECT SUM(annual_spend) FROM customers), 2) AS spend_percentage,
    COUNT(CASE WHEN status = 'Active' THEN 1 END) AS active_customers,
    ROUND(COUNT(CASE WHEN status = 'Active' THEN 1 END) * 100.0 / COUNT(DISTINCT customer_id), 2) AS retention_rate
FROM customers
GROUP BY segment
ORDER BY total_spend DESC;

-- 4. Monthly Sales Trend
SELECT 
    DATE_TRUNC('month', transaction_date)::DATE AS month,
    SUM(total_amount) AS revenue,
    COUNT(DISTINCT order_id) AS orders,
    COUNT(DISTINCT customer_id) AS unique_customers,
    ROUND(AVG(total_amount), 2) AS avg_order_value
FROM sales
GROUP BY DATE_TRUNC('month', transaction_date)
ORDER BY month DESC;

-- 5. Top 10 Customers by Revenue
SELECT 
    c.customer_id,
    c.customer_name,
    c.segment,
    c.region,
    COUNT(s.order_id) AS total_orders,
    SUM(s.total_amount) AS total_spent,
    ROUND(AVG(s.total_amount), 2) AS avg_order_value,
    MAX(s.transaction_date) AS last_purchase_date
FROM customers c
LEFT JOIN sales s ON c.customer_id = s.customer_id
GROUP BY c.customer_id, c.customer_name, c.segment, c.region
ORDER BY total_spent DESC
LIMIT 10;

-- 6. Quarterly Performance Comparison
SELECT 
    EXTRACT(YEAR FROM transaction_date) AS year,
    CEIL(EXTRACT(MONTH FROM transaction_date) / 3.0)::INT AS quarter,
    SUM(total_amount) AS quarterly_revenue,
    COUNT(DISTINCT order_id) AS orders,
    COUNT(DISTINCT customer_id) AS customers,
    ROUND(SUM(total_amount) / NULLIF(COUNT(DISTINCT customer_id), 0), 2) AS revenue_per_customer
FROM sales
GROUP BY year, quarter
ORDER BY year DESC, quarter DESC;
