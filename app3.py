import streamlit as st

st.title("Basic calculator")

num1 = st.number_input("Enter first number", value = 0, step = 1)
num2 = st.number_input("Enter second number", value = 0, step = 1)
operator = st.selectbox("Select operator", ["Addition", "Subtraction", "Multiplication", "Division"])

if st.button("Calculate"):
    if operator == "Addition":
        st.write("Result: ", num1 + num2)
    elif operator == "Subtraction":
        st.write("Result: ", num1 - num2)
    elif operator == "Multiplication":
        st.write("Result: ", num1 * num2)
    elif operator == "Division":
        if num2!=0:
            st.write("Result: ", num1 / num2)
        else:
            st.write("Error: Division by zero")