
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




-- =====================================================
-- QUERY 3: COUNTY PERFORMANCE
-- Purpose: Analyse transaction activity by county.
-- Uses JOIN to connect customers and transactions.
-- =====================================================

SELECT
    u.county,
    COUNT(t.txn_id) AS total_transactions,
    COUNT(DISTINCT t.user_id) AS active_customers,
    SUM(t.amount) AS total_value,
    ROUND(AVG(t.amount), 2) AS average_value
FROM transactions t
JOIN users u
    ON t.user_id = u.user_id
GROUP BY u.county
ORDER BY total_value DESC;

-- =====================================================
-- QUERY 4: FILTER PRODUCTS USING HAVING
-- Purpose: Identify products with more than
-- 1,500 transactions.
-- =====================================================

SELECT
    product,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_value
FROM transactions
GROUP BY product
HAVING COUNT(*) > 1500
ORDER BY total_value DESC;

-- =====================================================
-- QUERY 5: RANK COUNTIES BY TRANSACTION VALUE
-- Purpose: Rank counties using a SQL window function.
-- =====================================================

WITH county_summary AS (
    SELECT
        u.county,
        SUM(t.amount) AS total_value
    FROM transactions t
    JOIN users u
        ON t.user_id = u.user_id
    GROUP BY u.county
)

SELECT
    county,
    total_value,
    RANK() OVER (
        ORDER BY total_value DESC
    ) AS value_rank
FROM county_summary
ORDER BY value_rank;

-- =====================================================
-- QUERY 6: A/B EXPERIMENT CONVERSION ANALYSIS
-- Purpose: Compare customer conversion rates
-- between experimental groups.
-- =====================================================

SELECT
    "group",
    COUNT(*) AS total_users,
    SUM(converted) AS converted_users,
    COUNT(*) - SUM(converted) AS non_converted_users,
    ROUND(
        100.0 * SUM(converted) / COUNT(*), 2
    ) AS conversion_rate
FROM experiment
GROUP BY "group"
ORDER BY "group";
