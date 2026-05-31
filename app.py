
import streamlit as st
from calculations import build_projection
from charts import income_chart, corpus_chart
from exports import make_excel

st.set_page_config(page_title="NEOS Pro Calculator", layout="wide")

st.title("NEOS Pro 30-Year Income & FIRE Calculator")

st.sidebar.header("Portfolio Inputs")
spyi = st.sidebar.number_input("SPYI USD", value=12500.0)
qqqi = st.sidebar.number_input("QQQI USD", value=12500.0)
btci = st.sidebar.number_input("BTCI USD", value=5000.0)

df = build_projection(spyi, qqqi, btci)

c1,c2=st.columns(2)
with c1:
    st.plotly_chart(income_chart(df), use_container_width=True)
with c2:
    st.plotly_chart(corpus_chart(df), use_container_width=True)

st.dataframe(df, use_container_width=True)

excel = make_excel(df)
st.download_button("Download Excel", excel, "NEOS_Projection.xlsx")
