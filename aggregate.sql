-- SQLite. Expects Orders and Details with the column names in the model notes.
-- Order Date must be an ISO date. Run locally on your own authorized data.
WITH grouped AS (
  SELECT CASE WHEN o.State IN ('Maharashtra', 'Madhya Pradesh')
              THEN o.State ELSE 'Other states' END AS region,
         1 + (CAST(strftime('%m', o.[Order Date]) AS INTEGER) - 1) / 3 AS q,
         o.[Order ID] AS order_id, d.Amount, d.Profit, d.Quantity
  FROM Orders AS o JOIN Details AS d ON o.[Order ID] = d.[Order ID]
  WHERE strftime('%Y', o.[Order Date]) = '2018'
), breakdown AS (
  SELECT * FROM grouped
  UNION ALL
  SELECT 'All states', q, order_id, Amount, Profit, Quantity FROM grouped
)
SELECT region, q, SUM(Amount) AS sales, SUM(Profit) AS profit,
       SUM(Quantity) AS units, COUNT(DISTINCT order_id) AS orders
FROM breakdown
GROUP BY region, q ORDER BY region, q;
