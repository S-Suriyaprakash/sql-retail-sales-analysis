# Retail Sales Analytics

End-to-end portfolio project using **PostgreSQL, Python, Streamlit and Power BI**.
The included 8,000-row dataset is synthetic and intended for learning/demo use.

## Features
- SQL schema, data-quality checks, CTEs, joins-ready relational analysis, window functions and KPI queries.
- Python validation, analysis exports and a simple linear-trend forecast baseline.
- Interactive Streamlit dashboard with date, region, category and channel filters.
- Power BI data model, DAX measures and three-page dashboard specification.
- Business questions, data dictionary and setup documentation.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Run the analysis pipeline:
```bash
python -m src.analysis
```
Outputs are saved in `outputs/`.

## PostgreSQL
Create a database, run `sql/01_schema.sql`, import `data/retail_sales.csv` into `retail_sales`, then run `sql/02_analysis_queries.sql` and `sql/03_data_quality.sql`.
Example psql import:
```sql
\copy retail_sales FROM 'C:/path/to/retail_sales.csv' WITH (FORMAT csv, HEADER true);
```
See `powerbi/dashboard_guide.md` to build the Power BI report. The `.pbix` must be authored in Power BI Desktop.

## Structure
- `app.py` — interactive dashboard
- `data/` — synthetic source dataset
- `sql/` — PostgreSQL schema and analytics
- `src/` — Python analytics pipeline
- `powerbi/` — DAX and report design
- `docs/` — methodology, setup and data dictionary
- `tests/` — data validation test

## Metric definitions
Sales = net sales after discount; Profit = Sales − Cost; Margin = Profit / Sales;
Orders = distinct order IDs; AOV = Sales / Orders; Units = sum of quantity.
Forecasting is an illustrative baseline, not a production model. Discount correlations do not prove causation.
