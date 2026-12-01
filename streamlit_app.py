"""Streamlit UI for the research agent.

Place this file in the project root (next to main.py, .env and the src folder).
Run from the project root:

    pip install streamlit
    streamlit run streamlit_app.py
"""

import sys
import traceback
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

# Importing config first loads .env before any API client is created
from config import config  # noqa: E402
from agent import run_research  # noqa: E402

st.set_page_config(page_title="Research Agent", page_icon="🔬", layout="wide")

EXAMPLES = [
    "What is the FDA and what does it regulate?",
    "Latest developments in solid-state batteries",
    "How does mRNA vaccine technology work?",
]

if "history" not in st.session_state:
    st.session_state.history = []  # list of {"question": str, "report": str}


def set_question(text: str) -> None:
    st.session_state.question = text


# ---------- Sidebar ----------
with st.sidebar:
    st.header("⚙️ Settings")
    st.write(f"**Model:** `{getattr(config, 'llm_model', 'unknown')}`")
    st.write(f"**Max steps:** {getattr(config, 'Max_steps', 'n/a')}")
    st.write(f"**Temperature:** {getattr(config, 'Temperature', 'n/a')}")

    st.divider()
    st.subheader("Try an example")
    for i, example in enumerate(EXAMPLES):
        st.button(example, key=f"ex_{i}", on_click=set_question, args=(example,))

    st.divider()
    if st.button("🗑️ Clear history"):
        st.session_state.history = []
        st.rerun()

# ---------- Main ----------
st.title("🔬 Research Agent")
st.caption("Ask a question and the agent will search the web and write a report.")

with st.form("research_form"):
    question = st.text_input("Research question", key="question",
                             placeholder="e.g. What is the FDA?")
    submitted = st.form_submit_button("Research", type="primary")

if submitted:
    if not question.strip():
        st.warning("Please enter a question first.")
    else:
        try:
            with st.spinner("Researching... this can take a minute."):
                report = str(run_research(question.strip()))
            st.session_state.history.append(
                {"question": question.strip(), "report": report}
            )
        except Exception as exc:
            st.error(f"Error while researching: {exc}")
            with st.expander("Show details"):
                st.code(traceback.format_exc())

# Show the latest result (stored in session state so it survives reruns)
if st.session_state.history:
    latest = st.session_state.history[-1]
    st.subheader(latest["question"])
    st.markdown(latest["report"])
    st.download_button(
        "⬇️ Download report (.md)",
        data=f"# {latest['question']}\n\n{latest['report']}\n",
        file_name="report.md",
        mime="text/markdown",
    )

    older = st.session_state.history[:-1]
    if older:
        st.divider()
        st.subheader("Previous reports")
        for item in reversed(older):
            with st.expander(item["question"]):
                st.markdown(item["report"])