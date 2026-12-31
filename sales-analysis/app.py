from pathlib import Path

import pandas as pd
import streamlit as st

st.title("Online Store Sales Dashboard")
path = Path(__file__).parent / "data" / "clean_orders.csv"
if not path.exists():
    st.error("Run 'python main.py' first.")
    st.stop()

df = pd.read_csv(path, parse_dates=["date"])
cities = st.sidebar.multiselect("City", sorted(df["city"].unique()),
                                default=sorted(df["city"].unique()))
df = df[df["city"].isin(cities)]
if df.empty:
    st.warning("Select at least one city.")
    st.stop()

a, b = st.columns(2)
a.metric("Revenue", f"₹{df['revenue'].sum():,}")
b.metric("Orders", len(df))

st.subheader("Monthly sales")
st.line_chart(df.groupby(df["date"].dt.strftime("%m"))["revenue"].sum())
st.subheader("Revenue by city")
st.bar_chart(df.groupby("city")["revenue"].sum())
st.subheader("Revenue by product")
st.bar_chart(df.groupby("product")["revenue"].sum())
st.dataframe(df)
