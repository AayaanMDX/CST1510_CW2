import streamlit as st

st.title("Name and counter")

name = st.text_input("Enter name")

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("increase by 1"):
    st.session_state.count += 1

st.write("Counter total :", st.session_state.count)

#topic 1 challenge done