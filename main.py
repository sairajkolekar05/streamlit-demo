# app.py
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Data Dashboard", layout="wide")
st.title("Data Dashboard")

uploaded_file = st.sidebar.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is None:
    st.info("Upload a CSV file to get started.")
    st.stop()

df = pd.read_csv(uploaded_file)

st.sidebar.subheader("Filters")
columns = df.select_dtypes(include="number").columns.tolist()
if columns:
    metric = st.sidebar.selectbox("Choose a metric", columns)
else:
    st.warning("This CSV has no numeric columns to chart.")
    st.dataframe(df, use_container_width=True)
    st.stop()

st.subheader("Overview")
a, b, c = st.columns(3)
a.metric("Rows", f"{len(df):,}")
b.metric("Columns", len(df.columns))
c.metric(f"Average {metric}", f"{df[metric].mean():,.2f}")

left, right = st.columns(2)

with left:
    st.subheader(f"{metric} distribution")
    st.bar_chart(df[metric].dropna().value_counts().sort_index())

with right:
    st.subheader("Missing values")
    missing = df.isna().sum()
    st.bar_chart(missing[missing > 0] if missing.any() else pd.Series({"No missing values": 0}))

st.subheader("Data")
st.dataframe(df, use_container_width=True)

st.download_button(
    "Download filtered data as CSV",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="dashboard_data.csv",
    mime="text/csv",
)