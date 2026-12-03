
USE olist_ecommerce;

-- =========================================
-- 1. CUSTOMER PURCHASE BEHAVIOUR
-- =========================================

SELECT
    COUNT(DISTINCT c.customer_unique_id) AS total_customers,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(
        COUNT(DISTINCT o.order_id) /
        COUNT(DISTINCT c.customer_unique_id), 2
    ) AS average_orders_per_customer
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.order_status = 'delivered';


-- =========================================
-- 2. REPEAT CUSTOMER ANALYSIS
-- =========================================

SELECT
    customer_type,
    COUNT(*) AS total_customers,
    ROUND(
        COUNT(*) * 100.0 /
        SUM(COUNT(*)) OVER (), 2
    ) AS customer_percentage
FROM (
    SELECT
        c.customer_unique_id,
        CASE
            WHEN COUNT(DISTINCT o.order_id) > 1
                THEN 'Repeat Customer'
            ELSE 'One-Time Customer'
        END AS customer_type
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
) AS customer_summary
GROUP BY customer_type;


-- =========================================
-- 3. TOP 10 CATEGORIES BY REVENUE
-- =========================================

SELECT
    COALESCE(
        ct.product_category_name_english,
        p.product_category_name,
        'Unclassified'
    ) AS category_name,
    ROUND(SUM(oi.price), 2) AS total_revenue
FROM order_items oi
JOIN orders o
    ON oi.order_id = o.order_id
JOIN products p
    ON oi.product_id = p.product_id
LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY category_name
ORDER BY total_revenue DESC
LIMIT 10;


-- =========================================
-- 4. TOP 10 CATEGORIES BY ITEMS SOLD
-- =========================================

SELECT
    COALESCE(
        ct.product_category_name_english,
        p.product_category_name,
        'Unclassified'
    ) AS category_name,
    COUNT(*) AS total_items_sold
FROM order_items oi
JOIN orders o
    ON oi.order_id = o.order_id
JOIN products p
    ON oi.product_id = p.product_id
LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY category_name
ORDER BY total_items_sold DESC
LIMIT 10;


-- =========================================
-- 5. TOP 10 PRODUCTS BY REVENUE
-- =========================================

SELECT
    oi.product_id,
    COALESCE(
        ct.product_category_name_english,
        p.product_category_name,
        'Unclassified'
    ) AS category_name,
    COUNT(*) AS items_sold,
    ROUND(SUM(oi.price), 2) AS total_revenue
FROM order_items oi
JOIN orders o
    ON oi.order_id = o.order_id
JOIN products p
    ON oi.product_id = p.product_id
LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY oi.product_id, category_name
ORDER BY total_revenue DESC
LIMIT 10;
