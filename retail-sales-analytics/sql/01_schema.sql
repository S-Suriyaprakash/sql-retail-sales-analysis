DROP TABLE IF EXISTS retail_sales;
CREATE TABLE retail_sales (
 order_id VARCHAR(20) PRIMARY KEY,
 order_date DATE NOT NULL,
 customer_id VARCHAR(20) NOT NULL,
 customer_segment VARCHAR(30) NOT NULL,
 region VARCHAR(20) NOT NULL,
 city VARCHAR(50) NOT NULL,
 sales_channel VARCHAR(30) NOT NULL,
 category VARCHAR(50) NOT NULL,
 product VARCHAR(100) NOT NULL,
 quantity INTEGER NOT NULL CHECK(quantity >= 0),
 unit_price NUMERIC(12,2) NOT NULL CHECK(unit_price >= 0),
 discount_pct NUMERIC(5,2) NOT NULL CHECK(discount_pct BETWEEN 0 AND 1),
 sales NUMERIC(14,2) NOT NULL CHECK(sales >= 0),
 cost NUMERIC(14,2) NOT NULL CHECK(cost >= 0),
 profit NUMERIC(14,2) NOT NULL
);
CREATE INDEX idx_sales_date ON retail_sales(order_date);
CREATE INDEX idx_sales_region ON retail_sales(region);
CREATE INDEX idx_sales_category ON retail_sales(category);
CREATE INDEX idx_sales_customer ON retail_sales(customer_id);
