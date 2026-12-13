import streamlit as st


def render_complexity():
    st.markdown("<div class='glass-panel-title'>Complexity</div>", unsafe_allow_html=True)
    selected = st.radio(
        "Complexity",
        [
            "Beginner",
            "Intermediate",
            "Advanced",
        ],
        index=1,
        label_visibility="collapsed",
    )
    st.caption("Adjusts explanation depth for Q&A, summaries, MCQs, and flashcards.")
    return selected
