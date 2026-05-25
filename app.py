import streamlit as st
import requests
import json
import tempfile
import os

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.title("ChatbotBuilder-WL Admin Panel")

# Client Management
st.header("Client Management")
new_client_name = st.text_input("New Client Name")
if st.button("Create Client"):
    res = requests.post(f"{API_URL}/clients", json={"name": new_client_name})
    if res.status_code == 200:
        st.success(f"Created client: {res.json()['client_id']}")
    else:
        st.error(f"Error: {res.text}")

st.divider()

# Operations for a specific client
client_id = st.text_input("Enter Client ID to manage")

if client_id:
    st.header(f"Managing Client: {client_id}")

    # 1. Ingest Data
    st.subheader("1. Ingest Data")
    source_type = st.selectbox("Source Type", ["text", "url", "pdf"])

    if source_type == "text":
        source_content = st.text_area("Text Content")
        if st.button("Ingest Text"):
            res = requests.post(f"{API_URL}/clients/{client_id}/ingest", json={
                "source": source_content,
                "source_type": "text"
            })
            st.json(res.json())

    elif source_type == "url":
        source_url = st.text_input("URL")
        if st.button("Ingest URL"):
            res = requests.post(f"{API_URL}/clients/{client_id}/ingest", json={
                "source": source_url,
                "source_type": "url"
            })
            st.json(res.json())

    elif source_type == "pdf":
        uploaded_file = st.file_uploader("Upload PDF", type="pdf")
        if uploaded_file is not None and st.button("Ingest PDF"):
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                tmp.write(uploaded_file.getvalue())
                tmp_path = tmp.name

            res = requests.post(f"{API_URL}/clients/{client_id}/ingest", json={
                "source": tmp_path,
                "source_type": "pdf"
            })
            st.json(res.json())
            os.unlink(tmp_path)

    # 2. Test Chat
    st.subheader("2. Test Chat")
    question = st.text_input("Question")
    if st.button("Ask"):
        res = requests.post(f"{API_URL}/clients/{client_id}/chat", json={
            "question": question
        })
        st.json(res.json())

    # 3. Embed Widget
    st.subheader("3. Embed Widget")
    embed_code = f"""<script src="{API_URL}/clients/{client_id}/widget.js"></script>"""
    st.code(embed_code, language="html")
