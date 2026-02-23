import streamlit as st

st.title("Simple chatbot")

Question = st.text_input("Ask a question")

if st.button("send"):
    st.write("You: ", Question)
    st.write("Bot: ", "Thinking... I will reply soon")