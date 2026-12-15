SELECT COUNT(*) row_count FROM retail_sales;
SELECT COUNT(*) duplicate_ids FROM (SELECT order_id FROM retail_sales GROUP BY order_id HAVING COUNT(*)>1) x;
SELECT COUNT(*) invalid_amounts FROM retail_sales WHERE sales<0 OR cost<0 OR quantity<0;
SELECT COUNT(*) profit_mismatches FROM retail_sales WHERE ABS(profit-(sales-cost))>0.02;
SELECT COUNT(*) invalid_discounts FROM retail_sales WHERE discount_pct<0 OR discount_pct>1;
