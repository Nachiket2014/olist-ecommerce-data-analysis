
USE olist_ecommerce;

-- =========================================
-- 1. PAYMENT METHOD ANALYSIS
-- =========================================

SELECT
    payment_type,
    COUNT(*) AS total_payment_records,
    ROUND(SUM(payment_value), 2) AS total_payment,
    ROUND(AVG(payment_value), 2) AS average_payment
FROM payments
GROUP BY payment_type
ORDER BY total_payment DESC;


-- =========================================
-- 2. TOP 10 SELLERS BY REVENUE
-- =========================================

SELECT
    oi.seller_id,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    COUNT(*) AS total_items_sold,
    ROUND(SUM(oi.price), 2) AS total_revenue
FROM order_items oi
JOIN orders o
    ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY oi.seller_id
ORDER BY total_revenue DESC
LIMIT 10;


-- =========================================
-- 3. DELIVERY PERFORMANCE
-- =========================================

SELECT
    COUNT(*) AS total_orders_with_delivery_dates,
    ROUND(
        AVG(
            DATEDIFF(
                order_delivered_customer_date,
                order_purchase_timestamp
            )
        ), 2
    ) AS average_delivery_days,
    SUM(
        CASE
            WHEN order_delivered_customer_date <= order_estimated_delivery_date
            THEN 1 ELSE 0
        END
    ) AS on_time_or_early_orders,
    SUM(
        CASE
            WHEN order_delivered_customer_date > order_estimated_delivery_date
            THEN 1 ELSE 0
        END
    ) AS late_orders
FROM orders
WHERE order_status = 'delivered'
  AND order_purchase_timestamp IS NOT NULL
  AND order_delivered_customer_date IS NOT NULL
  AND order_estimated_delivery_date IS NOT NULL;


-- =========================================
-- 4. REVIEW SCORE DISTRIBUTION
-- =========================================

SELECT
    review_score,
    COUNT(*) AS total_reviews,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2
    ) AS review_percentage
FROM reviews
WHERE review_score IS NOT NULL
GROUP BY review_score
ORDER BY review_score;


-- =========================================
-- 5. OVERALL REVIEW PERFORMANCE
-- =========================================

SELECT
    COUNT(*) AS total_reviews,
    ROUND(AVG(review_score), 2) AS average_review_score,
    SUM(
        CASE
            WHEN review_score IN (4, 5) THEN 1 ELSE 0
        END
    ) AS positive_reviews,
    SUM(
        CASE
            WHEN review_score IN (1, 2) THEN 1 ELSE 0
        END
    ) AS negative_reviews
FROM reviews
WHERE review_score IS NOT NULL;
