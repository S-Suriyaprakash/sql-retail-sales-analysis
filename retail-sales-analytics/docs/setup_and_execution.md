# Setup and execution

1. Install Python 3.10+.
2. Open a terminal in the project directory.
3. Create/activate a virtual environment.
4. Run `pip install -r requirements.txt`.
5. Run `streamlit run app.py` for the dashboard.
6. Run `python -m src.analysis` for summary CSV outputs.
7. For PostgreSQL, create a database, execute `sql/01_schema.sql`, import the CSV, then run SQL analysis and quality checks.
8. For Power BI, follow `powerbi/dashboard_guide.md`.

If Streamlit is not found, activate the environment and reinstall requirements. Run commands from the project root so relative paths resolve.
