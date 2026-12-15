from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "retail_sales.csv"
OUT = ROOT / "outputs"

def load_and_validate(path=DATA):
    df = pd.read_csv(path, parse_dates=["order_date"])
    required = {"order_id","order_date","customer_id","region","category","product","quantity","sales","cost","profit"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    if df.order_id.duplicated().any():
        raise ValueError("order_id must be unique in this dataset")
    if (df[["quantity","sales","cost"]] < 0).any().any():
        raise ValueError("Quantity, sales and cost must be non-negative")
    if not np.allclose(df.profit, df.sales-df.cost, atol=0.02):
        raise ValueError("Profit does not reconcile to sales minus cost")
    return df

def baseline_forecast(monthly, periods=3):
    # Simple linear trend baseline; validate before any real business use.
    y = monthly.sales.to_numpy(dtype=float)
    x = np.arange(len(y))
    slope, intercept = np.polyfit(x,y,1) if len(y) >= 2 else (0,float(y.mean()))
    future = np.arange(len(y),len(y)+periods)
    last = pd.Period(monthly.month.iloc[-1],freq="M")
    return pd.DataFrame({"month":[str(last+i) for i in range(1,periods+1)],
                         "forecast_sales":np.maximum(0,slope*future+intercept).round(2)})

def main():
    df = load_and_validate()
    OUT.mkdir(exist_ok=True)
    kpis = pd.DataFrame([{"sales":df.sales.sum(),"profit":df.profit.sum(),
        "orders":df.order_id.nunique(),"units":df.quantity.sum(),
        "average_order_value":df.sales.sum()/df.order_id.nunique(),
        "profit_margin":df.profit.sum()/df.sales.sum()}])
    monthly = df.assign(month=df.order_date.dt.to_period("M").astype(str)).groupby("month",as_index=False).agg(
        sales=("sales","sum"),profit=("profit","sum"),orders=("order_id","nunique"))
    category = df.groupby("category",as_index=False).agg(sales=("sales","sum"),profit=("profit","sum"),units=("quantity","sum"))
    products = df.groupby("product",as_index=False).agg(sales=("sales","sum"),profit=("profit","sum"),units=("quantity","sum")).sort_values("sales",ascending=False)
    kpis.to_csv(OUT/"kpi_summary.csv",index=False)
    monthly.to_csv(OUT/"monthly_performance.csv",index=False)
    category.to_csv(OUT/"category_performance.csv",index=False)
    products.to_csv(OUT/"product_performance.csv",index=False)
    baseline_forecast(monthly).to_csv(OUT/"baseline_forecast.csv",index=False)
    print("Analysis complete. Results saved to outputs/")
    print(kpis.to_string(index=False))

if __name__ == "__main__":
    main()
