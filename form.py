import streamlit as st
from datetime import date

st.markdown(
    """
    <style>
    .stButton > button {
        background-color: blue;
        color: white;
        border-radius: 5px;
    }
    </style>    
    """,
    unsafe_allow_html=True
)   

st.title("Basic Form")

with st.form("user_form"):
    st.subheader("Personal Details")

    first_name = st.text_input("First Name")
    last_name = st.text_input("Last Name")
    dob = st.date_input("Date of Birth", value=date(2000, 1, 1), max_value=date.today())
    age = st.number_input("Age", min_value=0, max_value=150, step=1)

    submitted = st.form_submit_button("Submit")

if submitted:
    if not first_name or not last_name:
        st.error("Please fill in both First Name and Last Name.")
    else:
        st.success("Form submitted successfully!")
        st.write("First Name: " + first_name)
        st.write("Last Name: " + last_name)
        st.write("Date of Birth: " + str(dob))
        st.write("Age: " + str(age))
