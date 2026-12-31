import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv

from src.quality import clean, find_issues
from src.sql_agent import ask_llm, run_sql

load_dotenv()
st.set_page_config(page_title="Data Quality Copilot", layout="wide")
st.title("Data Quality Copilot")

upload = st.file_uploader("Upload a CSV (or explore the sample below)", type="csv")
try:
    df = pd.read_csv(upload or "data/sample_orders.csv")
except (pd.errors.ParserError, pd.errors.EmptyDataError, UnicodeDecodeError):
    st.error("Could not read this file. Upload a UTF-8 CSV with a header row.")
    st.stop()

if st.checkbox("Apply safe cleaning (trim spaces, remove duplicates)"):
    df, log = clean(df)
    st.write(log or "Nothing to clean.")
    st.download_button("Download cleaned CSV", df.to_csv(index=False), "cleaned.csv")

quality, charts, ask = st.tabs(["Quality report", "Dashboard", "Ask your data"])

with quality:
    issues = find_issues(df)
    a, b, c = st.columns(3)
    a.metric("Rows", len(df))
    b.metric("Columns", df.shape[1])
    c.metric("Issues found", len(issues))
    st.dataframe(issues, hide_index=True)
    st.dataframe(df.head(50), hide_index=True)

with charts:
    numbers = df.select_dtypes("number").columns.tolist()
    groups = [c for c in df.columns if c not in numbers]
    if numbers and groups:
        group = st.selectbox("Group by", groups)
        value = st.selectbox("Total of", numbers, index=len(numbers) - 1)
        totals = df.groupby(group, as_index=False)[value].sum()
        st.plotly_chart(px.bar(totals.nlargest(10, value), x=group, y=value))
    else:
        st.info("Charts need at least one text column and one number column.")

with ask:
    st.caption("Column names, types and your question are sent to the AI provider.")
    question = st.text_input("Question", placeholder="Total amount by city")
    if st.button("Get answer") and question:
        try:
            sql = ask_llm(df, question)
            st.code(sql, language="sql")
            st.dataframe(run_sql(df, sql), hide_index=True)
        except Exception as error:  # show any API or SQL failure to the user
            st.error(f"Could not answer: {error}")
