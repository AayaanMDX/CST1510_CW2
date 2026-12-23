import streamlit as st
import pandas as pd
st.set_page_config(page_title="Dashboard")
data = pd.DataFrame({"progress": [70,10,33]}, index=["model-a","model-b","model-c"])

st.bar_chart(data)

st.button("Click me", key = "left_click")
st.button("Click me", key = "right_click")

@st.cache_data
def slow_loading(n):
    return pd.DataFrame({"x": range(n)})

df = slow_loading(5)
st.write(df)