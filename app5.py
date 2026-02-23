import streamlit as st

st.markdown(
    """
    <style>
    .stButton > button {
        background-color: green;
        color: white;
        border-radius: 5px;
    }
    </style>    
    """,
    unsafe_allow_html=True
)


st.title("Welcome to basic streamlit app")

age = st.slider("Enter your age", 1, 100)
city = st.selectbox("Select your city  ", ["Nashik","Mumbai", "Delhi", "Bangalore", "Hyderabad"])

if st.button("Submit"):
    st.write("You are", age, "years old and you live in", city)