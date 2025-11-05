"""
streamlit_app.py
----------------
Interactive Streamlit dashboard for E-Commerce Sales Analytics.
Run: streamlit run dashboard/streamlit_app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(
    page_title="E-Commerce Sales Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "processed" / "ecommerce_cleaned.csv"


@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH, parse_dates=["OrderDate"])
    return df


df = load_data()

# ── Sidebar filters ───────────────────────────────────────────────────────────
st.sidebar.title("🛒 Sales Dashboard")
st.sidebar.markdown("---")

selected_categories = st.sidebar.multiselect(
    "Product Category", sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)
selected_countries = st.sidebar.multiselect(
    "Country", sorted(df["Country"].unique()),
    default=sorted(df["Country"].unique())
)
selected_status = st.sidebar.multiselect(
    "Shipping Status", sorted(df["ShippingStatus"].unique()),
    default=sorted(df["ShippingStatus"].unique())
)

mask = (
    df["Category"].isin(selected_categories) &
    df["Country"].isin(selected_countries) &
    df["ShippingStatus"].isin(selected_status)
)
filtered = df[mask]

# ── Page header ───────────────────────────────────────────────────────────────
st.title("🛒 E-Commerce Sales Analytics Dashboard")
st.markdown("**2023 Sales Performance | Global Online Retail**")
st.markdown("---")

# ── KPI cards ─────────────────────────────────────────────────────────────────
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("💰 Total Revenue",    f"${filtered['TotalPrice'].sum():,.0f}")
k2.metric("📦 Total Orders",     f"{len(filtered):,}")
k3.metric("👥 Unique Customers", f"{filtered['CustomerID'].nunique():,}")
k4.metric("📊 Avg Order Value",  f"${filtered['TotalPrice'].mean():,.2f}")
k5.metric("⭐ Avg Rating",        f"{filtered['Rating'].mean():.2f}")

st.markdown("---")

# ── Row 1: Monthly trend + Category breakdown ─────────────────────────────────
col1, col2 = st.columns([2, 1])

with col1:
    monthly = filtered.groupby("Month")["TotalPrice"].sum().reset_index()
    month_labels = {i: m for i, m in enumerate(
        ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"], start=1)}
    monthly["MonthName"] = monthly["Month"].map(month_labels)
    fig = px.area(monthly, x="MonthName", y="TotalPrice",
                  title="Monthly Revenue Trend",
                  labels={"TotalPrice": "Revenue ($)", "MonthName": "Month"},
                  color_discrete_sequence=["#4C72B0"])
    fig.update_traces(fill="tozeroy")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    cat_rev = filtered.groupby("Category")["TotalPrice"].sum().sort_values(ascending=False)
    fig = px.pie(values=cat_rev.values, names=cat_rev.index,
                 title="Revenue Share by Category",
                 color_discrete_sequence=px.colors.qualitative.Set2)
    fig.update_traces(textposition="inside", textinfo="percent+label")
    st.plotly_chart(fig, use_container_width=True)

# ── Row 2: Country map + Shipping status ─────────────────────────────────────
col3, col4 = st.columns([2, 1])

with col3:
    country_rev = filtered.groupby("Country")["TotalPrice"].sum().reset_index()
    fig = px.choropleth(country_rev, locations="Country", locationmode="country names",
                        color="TotalPrice", title="Revenue by Country",
                        color_continuous_scale="Blues",
                        labels={"TotalPrice": "Revenue ($)"})
    st.plotly_chart(fig, use_container_width=True)

with col4:
    ss = filtered["ShippingStatus"].value_counts()
    colors = {"Delivered": "#2ecc71", "Shipped": "#3498db",
              "Processing": "#f39c12", "Returned": "#e74c3c", "Cancelled": "#95a5a6"}
    fig = px.pie(values=ss.values, names=ss.index,
                 title="Shipping Status",
                 color=ss.index,
                 color_discrete_map=colors)
    st.plotly_chart(fig, use_container_width=True)

# ── Row 3: Heatmap ───────────────────────────────────────────────────────────
st.subheader("📅 Revenue Heatmap: Category × Month")
pivot = filtered.pivot_table(values="TotalPrice", index="Category",
                              columns="Month", aggfunc="sum", fill_value=0)
pivot.columns = [month_labels.get(c, c) for c in pivot.columns]
fig = px.imshow(pivot / 1000, text_auto=".0f", aspect="auto",
                color_continuous_scale="YlOrRd",
                labels={"color": "Revenue ($K)"},
                title="Revenue Heatmap ($K)")
st.plotly_chart(fig, use_container_width=True)

# ── Row 4: Payment methods + Discount ────────────────────────────────────────
col5, col6 = st.columns(2)

with col5:
    pm = filtered.groupby("PaymentMethod")["TotalPrice"].sum().sort_values(ascending=False)
    fig = px.bar(x=pm.index, y=pm.values, title="Revenue by Payment Method",
                 labels={"x": "Method", "y": "Revenue ($)"},
                 color=pm.index, color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig, use_container_width=True)

with col6:
    disc = filtered.groupby("DiscountPct")["TotalPrice"].mean().reset_index()
    fig = px.bar(disc, x="DiscountPct", y="TotalPrice",
                 title="Avg Order Value by Discount %",
                 labels={"DiscountPct": "Discount %", "TotalPrice": "Avg Order Value ($)"},
                 color_discrete_sequence=["#DD8452"])
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.markdown("*Built with Python · Streamlit · Plotly | Data Analytics Portfolio — Anil*")
