
-- =====================================================
-- QUERY 1: OVERALL BUSINESS KPIs
-- Purpose: Summarize key business performance metrics.
-- =====================================================

SELECT
    (SELECT COUNT(DISTINCT user_id)
     FROM users) AS registered_customers,

    (SELECT COUNT(DISTINCT user_id)
     FROM transactions) AS active_customers,

    (SELECT COUNT(*)
     FROM transactions) AS total_transactions,

    (SELECT SUM(amount)
     FROM transactions) AS total_transaction_value,

    (SELECT ROUND(AVG(amount), 2)
     FROM transactions) AS average_transaction_value;


-- =====================================================
-- QUERY 2: PRODUCT PERFORMANCE
-- Purpose: Compare transaction activity and value
-- across mobile money products.
-- =====================================================

SELECT
    product,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_value,
    ROUND(AVG(amount), 2) AS average_value
FROM transactions
GROUP BY product
ORDER BY total_value DESC;
