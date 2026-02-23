import streamlit as st

st.title("Welcome to basic streamlit app")

age = st.slider("Enter your age", 1, 100)
city = st.selectbox("Select your city  ", ["Nashik","Mumbai", "Delhi", "Bangalore", "Hyderabad"])

if st.button("Submit"):
    st.write("You are", age, "years old and you live in", city) 