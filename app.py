"""Streamlit chat app for the HR Policy Assistant.

Run with: streamlit run app.py
"""

import sys
from pathlib import Path
from hr_assistant.logger import get_logger
logger = get_logger(__name__)
# Ensure project root is in sys.path
file_dir = Path(__file__).resolve().parent
root_dir = file_dir if (file_dir / "hr_assistant").exists() else file_dir.parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))

import streamlit as st
from hr_assistant.pipeline import ask, build_hr_assistant

st.set_page_config(page_title="HR Policy Assistant", page_icon="🤖")
st.title("🤖 HR Policy Assistant")
st.caption("Ask me anything about the company HR policy document.")


@st.cache_resource(show_spinner="Setting up the assistant (only happens once)...")
def get_agent():
    return build_hr_assistant()


agent = get_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show the past conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get a new question from the user
question = st.chat_input("Ask a question about HR policy...")

if question:
    logger.info("=== stremlit run: new question received ===")
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = ask(agent, question)
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
