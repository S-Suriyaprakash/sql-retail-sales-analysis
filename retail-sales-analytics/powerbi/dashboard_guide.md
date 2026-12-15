# Power BI dashboard guide

## Model
Import `data/retail_sales.csv`. Set order_date to Date, quantity to Whole Number, and financial fields to Decimal Number.
Create a calendar table:
```DAX
Calendar = CALENDAR(MIN(retail_sales[order_date]),MAX(retail_sales[order_date]))
```
Create a one-to-many relationship Calendar[Date] → retail_sales[order_date]. Add Year, Month Number and Year Month columns; sort Month by Month Number. Add measures from `measures.dax`.

## Page 1 — Executive Overview
KPI cards: Sales, Profit, Orders, AOV, Margin. Add monthly sales line chart, sales/profit by region, channel mix donut and slicers for date, region, category and segment.

## Page 2 — Product & Category
Top 10 products bar chart; category/product matrix with sales, profit, units and margin; product scatter chart for sales vs profit.

## Page 3 — Customer & Channel
Sales by customer segment, customer summary table, channel sales and margin. Add customer drill-through if desired.

Use a consistent navy/blue/white theme, readable labels and tooltips. The `.pbix` report is created in Power BI Desktop; this project includes the data, measures and build specification.
