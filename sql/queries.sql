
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
