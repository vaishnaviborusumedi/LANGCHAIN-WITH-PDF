import streamlit as st
import requests

st.set_page_config(page_title="Multi-File RAG", layout="wide")

st.title("📄 Multi-File RAG Chatbot")

# Upload section
uploaded_files = st.file_uploader("Upload PDFs", accept_multiple_files=True)

if st.button("Upload & Process"):
    if uploaded_files:
        files = [("files", (file.name, file, "application/pdf")) for file in uploaded_files]
        res = requests.post("http://127.0.0.1:8000/upload/", files=files)
        st.success(res.json())
    else:
        st.warning("Upload files first")

# Chat section
query = st.text_input("Ask a question")

if st.button("Ask"):
    if query:
        res = requests.post("http://127.0.0.1:8000/query/", params={"q": query})
        st.write(res.json().get("response"))
    else:
        st.warning("Enter a question")