-- SQLite queries for the sales table
SELECT category, SUM(revenue) AS revenue, SUM(profit) AS profit FROM sales GROUP BY category ORDER BY revenue DESC;
SELECT substr(date,1,7) AS month, SUM(revenue) AS revenue FROM sales GROUP BY month ORDER BY month;
SELECT region, SUM(profit) AS profit FROM sales GROUP BY region ORDER BY profit DESC;
SELECT product, SUM(quantity) AS units FROM sales GROUP BY product ORDER BY units DESC;
