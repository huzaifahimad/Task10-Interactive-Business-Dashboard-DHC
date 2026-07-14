"""
Task 10: Interactive Business Dashboard in Streamlit
Intern: Huzaifa Himad | Intern ID: DHC 2724
DevelopersHub Corporation — Data Science & Analytics Internship

Run with:  streamlit run app.py
"""

import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Global Superstore Dashboard", layout="wide")


@st.cache_data
def load_data():
    df = pd.read_csv("Global_Superstore2.csv", encoding="latin1")
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    return df


df = load_data()

# ----------------------------- Sidebar Filters -----------------------------
st.sidebar.header("Filters")

regions = st.sidebar.multiselect(
    "Region", options=sorted(df["Region"].unique()), default=None
)
categories = st.sidebar.multiselect(
    "Category", options=sorted(df["Category"].unique()), default=None
)
subcategories = st.sidebar.multiselect(
    "Sub-Category", options=sorted(df["Sub-Category"].unique()), default=None
)

filtered = df.copy()
if regions:
    filtered = filtered[filtered["Region"].isin(regions)]
if categories:
    filtered = filtered[filtered["Category"].isin(categories)]
if subcategories:
    filtered = filtered[filtered["Sub-Category"].isin(subcategories)]

# ----------------------------- Header -----------------------------
st.title("📊 Global Superstore — Business Performance Dashboard")
st.caption("Huzaifa Himad | Intern ID: DHC 2724 | DevelopersHub Corporation")

if filtered.empty:
    st.warning("No data matches the selected filters.")
    st.stop()

# ----------------------------- KPIs -----------------------------
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${filtered['Sales'].sum():,.0f}")
col2.metric("Total Profit", f"${filtered['Profit'].sum():,.0f}")
col3.metric("Orders", f"{filtered['Order ID'].nunique():,}")
margin = (filtered["Profit"].sum() / filtered["Sales"].sum() * 100) if filtered["Sales"].sum() else 0
col4.metric("Profit Margin", f"{margin:.1f}%")

st.markdown("---")

# ----------------------------- Charts -----------------------------
left, right = st.columns(2)

with left:
    st.subheader("Sales Over Time")
    ts = filtered.set_index("Order Date").resample("ME")["Sales"].sum().reset_index()
    fig_ts = px.line(ts, x="Order Date", y="Sales", markers=True)
    st.plotly_chart(fig_ts, use_container_width=True)

with right:
    st.subheader("Profit by Category")
    cat_profit = filtered.groupby("Category", as_index=False)["Profit"].sum()
    fig_cat = px.bar(cat_profit, x="Category", y="Profit", color="Category")
    st.plotly_chart(fig_cat, use_container_width=True)

left2, right2 = st.columns(2)

with left2:
    st.subheader("Sales by Sub-Category")
    subcat_sales = filtered.groupby("Sub-Category", as_index=False)["Sales"].sum().sort_values("Sales")
    fig_sub = px.bar(subcat_sales, x="Sales", y="Sub-Category", orientation="h")
    st.plotly_chart(fig_sub, use_container_width=True)

with right2:
    st.subheader("Top 5 Customers by Sales")
    top_customers = (
        filtered.groupby("Customer Name", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
        .head(5)
    )
    fig_top = px.bar(top_customers, x="Sales", y="Customer Name", orientation="h", color="Sales")
    st.plotly_chart(fig_top, use_container_width=True)

st.markdown("---")
st.subheader("Regional Performance")
region_perf = filtered.groupby("Region", as_index=False)[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
st.dataframe(region_perf, use_container_width=True)

with st.expander("View Filtered Raw Data"):
    st.dataframe(filtered, use_container_width=True)
