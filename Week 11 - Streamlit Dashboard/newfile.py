import streamlit as st
import pandas as pd

'''
st.title("Widgets, text inputs, buttons and sliders usage (walkthrough - 01)")

name = st.text_input("Your name")
if st.button("Scan now"):
    st.write("Scanning...")

st.slider("Slider", 10, 65, 10, 20)

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1
st.write(st.session_state.count)
st.write("Total: ", st.session_state.count)

if "score" not in st.session_state:
    st.session_state.score = 0

if st.button("Add 5 points"):
    st.session_state.score += 5
st.write("Score: ", st.session_state.score)

if st.button("Reset"):
    st.session_state.count = 0
    st.session_state.score = 0
'''
st.title("walkthrough - 02")

# 1.

df = pd.DataFrame({
    "name" : ["aayaan","bob","mark","jane"],
    "marks" : [90,100,55,95],
    "grade" : ["pass", "pass", "fail", "pass"]
})

st.dataframe(df)

# 2.

st.success("system status: normal")

# 3.

thres = st.slider("marks", 0,100,0)
above_thres= df[df["marks"] > thres]
st.write(f"{len(above_thres)} Students with marks above {thres}")

# 4.

name = st.text_input("Enter name to search")
filtering = df[df["name"] == name]
st.write(filtering)

# 5.

'''st.bar_chart(filtered.groupby("city")["sales"].sum())'''

# topic 2 challenge:

df1 = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby", "Router-B"],
    "type": ["router", "switch", "access point", "router"],
    "open_issues": [12, 3, 0, 45],
})

options = ["all"] + sorted(df1["type"].unique())
type_selection = st.selectbox("choose a type", options)

if type_selection != "all":
    filtered = df1[df1["type"] == type_selection]
else:
    filtered = df1

st.dataframe(filtered)
st.metric("Showing", len(filtered))