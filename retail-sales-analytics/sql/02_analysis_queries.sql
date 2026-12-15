-- Executive KPIs
SELECT SUM(sales) total_sales, SUM(profit) total_profit,
 COUNT(DISTINCT order_id) orders, SUM(quantity) units_sold,
 ROUND(SUM(sales)/NULLIF(COUNT(DISTINCT order_id),0),2) aov,
 ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) margin_pct
FROM retail_sales;

-- Monthly trend and month-over-month growth (CTE + LAG window function)
WITH monthly AS (
 SELECT DATE_TRUNC('month',order_date)::date month,SUM(sales) sales,SUM(profit) profit
 FROM retail_sales GROUP BY 1
)
SELECT month,sales,profit,LAG(sales) OVER(ORDER BY month) previous_sales,
 ROUND(100.0*(sales-LAG(sales) OVER(ORDER BY month))/NULLIF(LAG(sales) OVER(ORDER BY month),0),2) mom_growth_pct
FROM monthly ORDER BY month;

-- Regional ranking
SELECT region,SUM(sales) sales,SUM(profit) profit,
 RANK() OVER(ORDER BY SUM(sales) DESC) sales_rank
FROM retail_sales GROUP BY region ORDER BY sales DESC;

-- Category share and margin
SELECT category,SUM(sales) sales,SUM(profit) profit,
 ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) margin_pct,
 ROUND(100.0*SUM(sales)/SUM(SUM(sales)) OVER(),2) sales_share_pct
FROM retail_sales GROUP BY category ORDER BY sales DESC;

-- Top 10 products
SELECT product,category,SUM(quantity) units,SUM(sales) revenue,SUM(profit) profit
FROM retail_sales GROUP BY product,category ORDER BY revenue DESC LIMIT 10;

-- Customer value proxy
SELECT customer_id,COUNT(DISTINCT order_id) orders,SUM(sales) lifetime_sales,SUM(profit) lifetime_profit
FROM retail_sales GROUP BY customer_id ORDER BY lifetime_sales DESC LIMIT 20;

-- Channel performance
SELECT sales_channel,COUNT(*) transactions,SUM(sales) sales,SUM(profit) profit,
 ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) margin_pct
FROM retail_sales GROUP BY sales_channel ORDER BY sales DESC;

-- Discount bands
SELECT CASE WHEN discount_pct=0 THEN 'No discount'
 WHEN discount_pct<=0.10 THEN '1-10%' WHEN discount_pct<=0.20 THEN '11-20%' ELSE 'Above 20%' END discount_band,
 COUNT(*) orders,SUM(sales) sales,SUM(profit) profit,
 ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) margin_pct
FROM retail_sales GROUP BY 1 ORDER BY 1;

-- Running monthly sales
WITH m AS (SELECT DATE_TRUNC('month',order_date)::date month,SUM(sales) sales FROM retail_sales GROUP BY 1)
SELECT month,sales,SUM(sales) OVER(ORDER BY month) running_sales FROM m ORDER BY month;

-- Reconciliation exceptions: expected to return zero rows
SELECT order_id FROM retail_sales WHERE ABS(profit-(sales-cost)) > 0.02;
