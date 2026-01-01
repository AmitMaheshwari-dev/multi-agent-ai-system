import streamlit as st
import requests

st.set_page_config(page_title="AI Agents System", layout="wide")

st.title("Multi-Agent AI System")

doc = st.text_area("Document (optional)")
query = st.text_input("Query (optional)")
internet = st.text_input("Internet Query (optional)")

if st.button("Run Agents"):
    payload = {}
    if doc: payload["document"] = doc
    if query: payload["query"] = query
    if internet: payload["internet"] = internet

    response = requests.post(
    "http://localhost:8000/process",
    json=payload
    )

    if response.status_code != 200:
        st.error(f"Backend returned status {response.status_code}")
        st.text(response.text)
    else:
        try:
            data = response.json()
        except Exception:
            st.error("Backend did not return JSON")
            st.text(response.text)
        else:
            st.subheader("Manager Agent Decision")
            st.json(data.get("manager_agent", {}))

            st.subheader("Agent Responses")
            st.json(data.get("agent_responses", {}))