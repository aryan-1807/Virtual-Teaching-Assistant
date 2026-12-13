import streamlit as st

def render_complexity():
    selected = st.radio(
        "Complexity",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ],
        index=1
    )
    st.caption("Adjusts explanation depth for Q&A, summaries, MCQs, and flashcards.")
    return selected