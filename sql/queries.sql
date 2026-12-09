-- 1. Customer acquisition performance
SELECT
    acquisition_channel,
    COUNT(DISTINCT customer_id) AS total_customers
FROM customers
GROUP BY acquisition_channel
ORDER BY total_customers DESC;

-- 2. Transaction performance by county
SELECT
    c.county,
    COUNT(t.transaction_id) AS total_transactions,
    COUNT(DISTINCT t.customer_id) AS active_customers,
    ROUND(SUM(t.amount), 2) AS total_transaction_value,
    ROUND(AVG(t.amount), 2) AS average_transaction_value
FROM transactions t
JOIN customers c
    ON t.customer_id = c.customer_id
GROUP BY c.county
ORDER BY total_transaction_value DESC;

-- 3. Product performance
SELECT
    product,
    COUNT(transaction_id) AS total_transactions,
    ROUND(SUM(amount), 2) AS total_value,
    ROUND(AVG(amount), 2) AS average_value
FROM transactions
GROUP BY product
ORDER BY total_value DESC;

-- 4. Monthly transaction trends
SELECT
    strftime('%Y-%m', transaction_date) AS transaction_month,
    COUNT(transaction_id) AS total_transactions,
    ROUND(SUM(amount), 2) AS total_value,
    ROUND(AVG(amount), 2) AS average_transaction_value,
    COUNT(DISTINCT customer_id) AS active_customers
FROM transactions
GROUP BY transaction_month
ORDER BY transaction_month;

-- 5. High-value customers using HAVING
SELECT
    customer_id,
    COUNT(transaction_id) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_spending
FROM transactions
GROUP BY customer_id
HAVING COUNT(transaction_id) >= 5
ORDER BY total_spending DESC;

-- 6. Customer acquisition value
SELECT
    c.acquisition_channel,
    COUNT(DISTINCT c.customer_id) AS acquired_customers,
    COUNT(t.transaction_id) AS total_transactions,
    ROUND(SUM(t.amount), 2) AS total_transaction_value,
    ROUND(
        SUM(t.amount) / COUNT(DISTINCT c.customer_id),
        2
    ) AS value_per_acquired_customer
FROM customers c
LEFT JOIN transactions t
    ON c.customer_id = t.customer_id
GROUP BY c.acquisition_channel
ORDER BY value_per_acquired_customer DESC;

-- 7. County ranking using window function
WITH county_summary AS (
    SELECT
        c.county,
        COUNT(t.transaction_id) AS total_transactions,
        ROUND(SUM(t.amount), 2) AS total_value
    FROM customers c
    JOIN transactions t
        ON c.customer_id = t.customer_id
    GROUP BY c.county
)

SELECT
    county,
    total_transactions,
    total_value,
    RANK() OVER (
        ORDER BY total_value DESC
    ) AS value_rank
FROM county_summary
ORDER BY value_rank;

-- 8. Customer transaction frequency
SELECT
    CASE
        WHEN transaction_count = 1 THEN 'One Transaction'
        WHEN transaction_count BETWEEN 2 AND 5 THEN '2-5 Transactions'
        WHEN transaction_count BETWEEN 6 AND 10 THEN '6-10 Transactions'
        ELSE 'More Than 10 Transactions'
    END AS frequency_group,
    COUNT(*) AS number_of_customers
FROM (
    SELECT
        customer_id,
        COUNT(transaction_id) AS transaction_count
    FROM transactions
    GROUP BY customer_id
)
GROUP BY frequency_group
ORDER BY number_of_customers DESC;

