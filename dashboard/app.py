import streamlit as st
import requests
import pandas as pd
import json

API_URL = "http://web:8000"  # In docker
# API_URL = "http://localhost:8000" # Local running

st.set_page_config(page_title="Rupeeq Dashboard", layout="wide")

st.title("💰 Rupeeq: The CRED for Gen-Z")

st.sidebar.header("User Panel")
user_id = st.sidebar.number_input("User ID", min_value=1, value=1)

# --- Score Section ---
st.header("Financial Health")
col1, col2, col3 = st.columns(3)

try:
    response = requests.get(f"{API_URL}/score/{user_id}")
    if response.status_code == 200:
        data = response.json()
        col1.metric("Rupeeq Score", data['score'], delta_color="normal")
        col2.write("**Key Factors:**")
        for f in data['factors']:
            col2.write(f"- {f}")
    else:
        col1.metric("Rupeeq Score", "N/A")
except Exception:
    st.error("Backend not reachable")

# --- Insights Section ---
st.header("💡 AI Insights & Savings")
try:
    response = requests.get(f"{API_URL}/insights/{user_id}")
    if response.status_code == 200:
        insights = response.json()
        for i in insights:
            with st.expander(f"Save ₹{i['savings_potential']}"):
                st.write(i['insight_text'])
                st.success(f"Action: {i['actionable_step']}")
except:
    pass

# --- Upload Section ---
st.header("📄 Upload Bank Statement")
uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
if uploaded_file is not None:
    if st.button("Analyze Statement"):
        files = {"file": ("statement.pdf", uploaded_file, "application/pdf")}
        with st.spinner("Parsing with Groq Llama-3..."):
            res = requests.post(f"{API_URL}/upload/statement?user_id={user_id}", files=files)
            if res.status_code == 200:
                st.success("Parsed successfully!")
                st.json(res.json())
            else:
                st.error("Failed to parse.")

# --- RAG Section ---
st.header("🤖 Rupeeq AI Assistant")
query = st.text_input("Ask about finance (e.g., 'What is a mutual fund?')")
if query:
    res = requests.post(f"{API_URL}/rag/ask", json={"query": query})
    if res.status_code == 200:
        st.info(res.json()['answer'])
