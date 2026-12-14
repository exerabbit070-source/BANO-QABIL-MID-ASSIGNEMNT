
import streamlit as st
from src.agent.graph import app
st.set_page_config(
    page_title="My Personal Research Assistant",
    page_icon="🤖",
    layout="centered"
)
st.title("My Personal Research Assistant")
st.write(
    "Enter a research topic below. Your personal AI research assistant "
    "will plan queries, search the web, read pages, and synthesize a cited report."
)
topic = st.text_input(
    "Research Topic:",
    placeholder="e.g., The evolution of LangGraph in 2026"
)
if st.button("Generate Report"):
    if topic.strip():
        with st.spinner(
            "Your personal research assistant is planning, researching, "
            "and writing... Please wait."
        ):
            initial_state = {
                "topic": topic,
                "sources": [],
                "queries": [],
                "report": "",
                "review_status": "",
                "review_feedback": ""
            }
            try:
                final_state = app.invoke(initial_state)

                st.success(
                    "Your research report has been generated and reviewed successfully!"
                )
                st.markdown("---")
                st.markdown(final_state["report"])
            except Exception as e:
                st.error(f"An error occurred while running the agent: {e}")

    else:
        st.warning("Please enter a topic to begin.")
