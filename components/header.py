import streamlit as st

MORTARBOARD_SVG = """
<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <path d="M12 4L2.5 8.6L12 13.2L21.5 8.6L12 4Z" fill="rgba(255,255,255,0.16)" stroke="rgba(255,255,255,0.92)" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M6.2 10.6V15.3C6.2 17.2 8.8 18.8 12 18.8C15.2 18.8 17.8 17.2 17.8 15.3V10.6" stroke="rgba(255,255,255,0.88)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5 8.6V14.1" stroke="rgba(191,219,254,0.92)" stroke-width="1.5" stroke-linecap="round"/>
  <circle cx="21.5" cy="14.9" r="1.15" fill="rgba(191,219,254,0.95)"/>
</svg>
"""


def render_header():
    st.markdown(
        f"""
        <div class="hero-header">
            <div class="logo-box">{MORTARBOARD_SVG}</div>
            <div class="main-title">Virtual Teaching Assistant</div>
            <div class="subtitle">Ask From Your Own File</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
