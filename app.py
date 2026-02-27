# app.py

import streamlit as st
from conversations import handle_stage
from utils import is_exit_command

st.set_page_config(page_title="TalentScout AI", layout="centered")

# Sidebar Help Section
st.sidebar.title("Help & Support")
st.sidebar.write("If you face issues during assessment:")
st.sidebar.write("📧 support@talentscout.ai")
st.sidebar.write("📞 +91-9000000000")
st.sidebar.write("This assessment is confidential and GDPR compliant.")

if "state" not in st.session_state:
    st.session_state.state = {
        "stage": "candidate_id",
        "data": {},
        "questions": [],
        "current_q": 0
    }
    st.session_state.messages = []

    st.session_state.messages.append({
        "role": "assistant",
        "content": """
Welcome to TalentScout AI Screening Assistant.

Before we begin, please enter your Unique Candidate ID (shared via email).
"""
    })

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Progress bar during interview
if st.session_state.state["stage"] == "interview":
    total = len(st.session_state.state["questions"])
    current = st.session_state.state["current_q"]
    st.progress(current / total)

if st.session_state.state["stage"] == "completed":
    st.progress(1.0)

user_input = st.chat_input("Type your response...")

if user_input:

    if is_exit_command(user_input):
        st.session_state.messages.append({
            "role": "assistant",
            "content": "Session ended. Thank you."
        })
        st.session_state.state["stage"] = "completed"
        st.rerun()

    st.session_state.messages.append({"role": "user", "content": user_input})

    reply = handle_stage(st.session_state.state, user_input)

    if reply:
        st.session_state.messages.append({
            "role": "assistant",
            "content": reply
        })

    st.rerun()