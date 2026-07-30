-- 1. Top 5 funds by AUM
SELECT * FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- 2. Average NAV
SELECT AVG(nav) AS avg_nav
FROM fact_nav;

-- 3. Total Transactions
SELECT COUNT(*) AS total_transactions
FROM fact_transactions;

-- 4. Total Investment
SELECT SUM(amount_inr) AS total_investment
FROM fact_transactions;

-- 5. Transactions by Type
SELECT transaction_type, COUNT(*)
FROM fact_transactions
GROUP BY transaction_type;

-- 6. Average Expense Ratio
SELECT AVG(expense_ratio_pct)
FROM fact_performance;

-- 7. Highest NAV
SELECT MAX(nav)
FROM fact_nav;

-- 8. Lowest NAV
SELECT MIN(nav)
FROM fact_nav;

-- 9. State-wise Transactions
SELECT state, COUNT(*)
FROM fact_transactions
GROUP BY state;

-- 10. Average AUM
SELECT AVG(aum_crore)
FROM fact_performance;