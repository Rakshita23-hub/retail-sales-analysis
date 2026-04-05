-- 1. Total Revenue
SELECT SUM(transaction_amount) AS total_revenue
FROM transactions;

-- 2. Total Transactions
SELECT COUNT(*) AS total_transactions
FROM transactions;

-- 3. Total Unique Customers
SELECT COUNT(DISTINCT customer_id) AS total_customers
FROM transactions;

-- 4. Monthly Sales Trend
SELECT month, SUM(transaction_amount) AS monthly_sales
FROM transactions
GROUP BY month
ORDER BY month;

-- 5. Yearly Sales Trend
SELECT year, SUM(transaction_amount) AS yearly_sales
FROM transactions
GROUP BY year
ORDER BY year;

-- 6. Top 10 Customers by Revenue
SELECT customer_id, SUM(transaction_amount) AS total_spent
FROM transactions
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;

-- 7. Average Transaction Value
SELECT AVG(transaction_amount) AS avg_transaction_value
FROM transactions;

-- 8. Highest Transaction
SELECT MAX(transaction_amount) AS highest_transaction
FROM transactions;

-- 9. Lowest Transaction
SELECT MIN(transaction_amount) AS lowest_transaction
FROM transactions;