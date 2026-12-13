import streamlit as st


def render_buttons(disabled=False):
    c1, c2, c3, c4, c5 = st.columns(5, gap="small")

    summarize = c1.button("Summarize", use_container_width=True, disabled=disabled)
    mcq = c2.button("Frame MCQ", use_container_width=True, disabled=disabled)
    flashcard = c3.button("Flashcards", use_container_width=True, disabled=disabled)
    qa = c4.button("Q/A", use_container_width=True, disabled=disabled)
    read = c5.button("Read Aloud", use_container_width=True, disabled=disabled)

    return summarize, mcq, flashcard, qa, read
