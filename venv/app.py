# app.py

import os

import streamlit as st

from workflows.graph import graph_app

from logs.log_generator import (
    generate_security_logs
)

# -----------------------------------
# Session Memory
# -----------------------------------

if "history" not in st.session_state:

    st.session_state.history = ""

# -----------------------------------
# Page Config
# -----------------------------------

st.set_page_config(
    page_title="AI SOC Security Analyst",
    layout="wide"
)

# -----------------------------------
# Title
# -----------------------------------

st.title("🚀 AI SOC Security Analyst")

st.markdown("""
Advanced Agentic AI platform for:

- Security incident investigation
- Threat detection
- SOC playbook retrieval
- MITRE ATT&CK analysis
- AI-powered RCA generation
- Cybersecurity operational intelligence
""")

# -----------------------------------
# Sidebar Upload
# -----------------------------------

st.sidebar.header("📂 Upload SOC Playbooks")

uploaded_file = st.sidebar.file_uploader(
    "Upload TXT document",
    type=["txt"]
)

# -----------------------------------
# Save Uploaded File
# -----------------------------------

if uploaded_file is not None:

    save_path = os.path.join(
        "docs",
        uploaded_file.name
    )

    with open(save_path, "wb") as f:

        f.write(uploaded_file.getbuffer())

    st.sidebar.success(
        f"{uploaded_file.name} uploaded successfully"
    )

# -----------------------------------
# User Question
# -----------------------------------

question = st.text_input(
    "Ask Security Investigation Question:",
    "Why was this security incident flagged?"
)

# -----------------------------------
# Run Investigation
# -----------------------------------

if st.button("Run Investigation"):

    # -----------------------------------
    # Generate Security Logs Automatically
    # -----------------------------------

    generate_security_logs()

    with st.spinner(
        "AI SOC agents investigating threats..."
    ):

        response = graph_app.invoke({

            "user_question": question,

            "conversation_history":
                st.session_state.history
        })

    st.success(
        "Security Investigation Completed"
    )

    # -----------------------------------
    # AI Report
    # -----------------------------------

    st.subheader(
        "📋 AI Security Investigation Report"
    )

    st.write(response["final_report"])

    # -----------------------------------
    # Save Conversation Memory
    # -----------------------------------

    st.session_state.history += f"""

USER:
{question}

AI REPORT:
{response['final_report']}

--------------------------------
"""

    # -----------------------------------
    # Security Logs
    # -----------------------------------

    st.subheader("🛡 Security Logs")

    with open(
        "logs/security_logs.txt",
        "r"
    ) as file:

        logs = file.read()

    st.code(logs)

    # -----------------------------------
    # Investigation Memory
    # -----------------------------------

    st.subheader("🧠 Investigation Memory")

    st.text_area(
        "Conversation History",
        st.session_state.history,
        height=300
    )