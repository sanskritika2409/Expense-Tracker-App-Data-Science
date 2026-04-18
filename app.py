import streamlit as st
import pandas as pd

df = pd.read_csv("data/expenses.csv")

st.title("💰 Expense Tracker Dashboard")

st.subheader("Raw Data")
st.dataframe(df)

st.subheader("Category-wise Spending")
st.bar_chart(df.groupby("Category")["Amount"].sum())

st.subheader("Monthly Spending")
df['Date'] = pd.to_datetime(df['Date'])
st.line_chart(df.groupby(df['Date'].dt.month)["Amount"].sum())