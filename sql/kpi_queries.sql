-- Business KPI Reporting Queries

-- 1. Executive KPI Summary
SELECT
    ROUND(SUM(CASE WHEN status = 'Completed' THEN revenue ELSE 0 END), 2) AS total_revenue,
    ROUND(SUM(CASE WHEN status = 'Completed' THEN revenue - cost ELSE 0 END), 2) AS gross_profit,
    COUNT(DISTINCT CASE WHEN status = 'Completed' THEN order_id END) AS completed_orders,
    COUNT(DISTINCT customer_id) AS unique_customers,
    ROUND(
        SUM(CASE WHEN status = 'Completed' THEN revenue - cost ELSE 0 END)
        / NULLIF(SUM(CASE WHEN status = 'Completed' THEN revenue ELSE 0 END), 0), 4
    ) AS profit_margin
FROM sales_transactions;

-- 2. Monthly Revenue Trend
SELECT
    DATE_TRUNC('month', order_date) AS month,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(revenue - cost), 2) AS gross_profit,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales_transactions
WHERE status = 'Completed'
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY month;

-- 3. Regional Performance
SELECT
    region,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(revenue - cost), 2) AS gross_profit,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM sales_transactions
WHERE status = 'Completed'
GROUP BY region
ORDER BY total_revenue DESC;

-- 4. Product Profitability
SELECT
    product,
    SUM(units) AS units_sold,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(revenue - cost), 2) AS gross_profit,
    ROUND(SUM(revenue - cost) / NULLIF(SUM(revenue), 0), 4) AS profit_margin
FROM sales_transactions
WHERE status = 'Completed'
GROUP BY product
ORDER BY gross_profit DESC;

-- 5. Channel Performance
SELECT
    channel,
    ROUND(SUM(revenue), 2) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(revenue) / NULLIF(COUNT(DISTINCT order_id), 0), 2) AS average_order_value
FROM sales_transactions
WHERE status = 'Completed'
GROUP BY channel
ORDER BY total_revenue DESC;
