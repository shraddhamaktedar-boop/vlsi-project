import streamlit as st
import pandas as pd
import numpy as np

st.title("Hello, Streamlit")
st.write("This is your first Streamlit app.")
st.text("Let's Get Started")

name = st.text_input("Enter your name:")

if st.button("Greet"):
    st.success(f"Hello, {name}")

df = pd.DataFrame(
    np.random.rand(10, 2),
    columns=["A", "B"]
)

st.line_chart(df)
st.bar_chart(df)

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.dataframe(df)

st.header("This is a header")

st.subheader("This is a subheader")

st.markdown(
    "**Bold**, *Italic*, `Code`, [Streamlit Website](https://streamlit.io)"
)

st.code(
    "for i in range(5):\n    print(i)",
    language="python"
)

st.text_input("What is your name?")
st.text_area("Write your message")
st.number_input("Pick a number",min_value=0, max_value=100)
st.slider("Choose a range", 0,100)
st.selectbox("Select a fruit",["Apple","Orange","Mango"])
st.multiselect("choose toppings",["cheese","Tomato","Olives"])
st.radio("pick one",["Option 1","Option 2"])
st.checkbox("I agree to the terms and conditions")

option=st.radio("choose view",["show chart","show Table"])
if option=="show chart":
    st.write("Char would be appear here")
else:
    st.write("table would be appear here")

#creating form
with st.form("Login form"):
    username = st.text_input("Enter username:")
    password = st.text_input("Password",type="password")
    submitted = st.form_submit_button("Login") 

    if submitted:
        st.success(f"Welcome{username}!")



