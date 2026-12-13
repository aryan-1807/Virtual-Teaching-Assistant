import streamlit as st


def render_header():
    hero_html = """<div class="hero-wrap">
<div class="hero-badge" aria-hidden="true">
<svg width="42" height="42" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="capGrad" x1="8" y1="14" x2="56" y2="50" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#e0e7ff"/>
<stop offset="50%" stop-color="#818cf8"/>
<stop offset="100%" stop-color="#22d3ee"/>
</linearGradient>
<linearGradient id="bandGrad" x1="18" y1="32" x2="46" y2="48" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#6366f1"/>
<stop offset="100%" stop-color="#a855f7"/>
</linearGradient>
</defs>
<path d="M32 12L6 24L32 36L58 24L32 12Z" fill="url(#capGrad)" stroke="#f8fafc" stroke-opacity="0.55" stroke-width="1.5" stroke-linejoin="round"/>
<path d="M16 29V41C16 45.5 23.2 49 32 49C40.8 49 48 45.5 48 41V29L32 36L16 29Z" fill="url(#bandGrad)" fill-opacity="0.88" stroke="#c7d2fe" stroke-opacity="0.45" stroke-width="1.3" stroke-linejoin="round"/>
<path d="M52 27V42" stroke="#22d3ee" stroke-width="2.4" stroke-linecap="round"/>
<circle cx="52" cy="44" r="3" fill="#22d3ee"/>
</svg>
</div>
<div class="main-title">Virtual Teaching Assistant</div>
<div class="subtitle-pill">Ask From Your Own Study Material</div>
</div>"""
    st.markdown(hero_html, unsafe_allow_html=True)
