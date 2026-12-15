from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Retail Sales Intelligence", page_icon="📊", layout="wide")
DATA = Path(__file__).parent / "data" / "retail_sales.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA, parse_dates=["order_date"])
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df

df = load_data()
st.title("Retail Sales Intelligence")
st.caption("Interactive business performance dashboard | Synthetic demo data")
with st.sidebar:
    st.header("Filters")
    dmin, dmax = df.order_date.min().date(), df.order_date.max().date()
    date_range = st.date_input("Order date range", (dmin, dmax), min_value=dmin, max_value=dmax)
    regions = st.multiselect("Region", sorted(df.region.unique()), default=sorted(df.region.unique()))
    categories = st.multiselect("Category", sorted(df.category.unique()), default=sorted(df.category.unique()))
    channels = st.multiselect("Sales channel", sorted(df.sales_channel.unique()), default=sorted(df.sales_channel.unique()))
if len(date_range) == 2:
    start, end = date_range
else:
    start, end = dmin, dmax
f = df[df.order_date.between(pd.Timestamp(start), pd.Timestamp(end)) & df.region.isin(regions) & df.category.isin(categories) & df.sales_channel.isin(channels)]
if f.empty:
    st.warning("No data matches these filters.")
    st.stop()
sales, profit = f.sales.sum(), f.profit.sum()
orders = f.order_id.nunique()
kpis = st.columns(5)
for col, label, value in zip(kpis, ["Sales","Profit","Orders","Average order value","Profit margin"],
    [f"₹{sales:,.0f}",f"₹{profit:,.0f}",f"{orders:,}",f"₹{sales/orders:,.0f}",f"{profit/sales:.1%}"]):
    col.metric(label, value)
monthly = f.groupby("month",as_index=False).agg(sales=("sales","sum"),profit=("profit","sum"))
region = f.groupby("region",as_index=False).sales.sum().sort_values("sales",ascending=False)
a,b = st.columns(2)
a.plotly_chart(px.line(monthly,x="month",y="sales",markers=True,title="Monthly sales trend"),use_container_width=True)
b.plotly_chart(px.bar(region,x="region",y="sales",title="Sales by region",text_auto=".2s"),use_container_width=True)
category = f.groupby("category",as_index=False).agg(sales=("sales","sum"),profit=("profit","sum"))
channel = f.groupby("sales_channel",as_index=False).sales.sum()
a,b = st.columns(2)
a.plotly_chart(px.bar(category,x="category",y="sales",color="profit",title="Category sales and profit"),use_container_width=True)
b.plotly_chart(px.pie(channel,names="sales_channel",values="sales",hole=.45,title="Sales channel mix"),use_container_width=True)
st.subheader("Top 10 products")
top = f.groupby("product",as_index=False).agg(sales=("sales","sum"),profit=("profit","sum"),units=("quantity","sum")).sort_values("sales",ascending=False).head(10)
st.dataframe(top,use_container_width=True,hide_index=True)
st.subheader("Discount vs. profit margin")
scatter = f.copy()
scatter["margin"] = scatter.profit / scatter.sales
st.plotly_chart(px.scatter(scatter,x="discount_pct",y="margin",color="category",hover_data=["product","region"]),use_container_width=True)
with st.expander("Explore filtered transactions"):
    st.dataframe(f,use_container_width=True,hide_index=True)
    st.download_button("Download filtered CSV",f.to_csv(index=False).encode(), "filtered_retail_sales.csv","text/csv")
