import streamlit as st
import requests

st.title("💻 Chat With Your Codebase")

st.write("Ask questions about your repository")

query = st.text_input("Enter your question")

if st.button("Ask"):

    res = requests.post(
        "http://127.0.0.1:8000/ask",
        json={"query": query}
    )

    # st.write(res.json()["answer"])

st.write("thank u ")
