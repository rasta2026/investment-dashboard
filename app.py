import streamlit as st
import pandas as pd
st.set_page_config(page_title="Investment Dashboard",layout="wide")
st.title("📊 داشبورد سرمایه گذاری")
try:
    df=pd.read_excel("Investment.xlsx.xlsx")
    st.metric("تعداد طرح ها",len(df))
    st.metric("جمع سرمایه", f"{df.iloc[:-1,4].sum():,.0f}" if df.shape[1]>4 else "-")
    st.dataframe(df)
except Exception as e:
    st.info("فایل data/Investment.xlsx را قرار دهید.")
    st.code(str(e))
