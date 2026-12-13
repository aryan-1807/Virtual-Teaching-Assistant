import streamlit as st

_DARK_THEME_OVERRIDES = """
:root {
    --canvas-bg: #07111e;
    --canvas-base-2: #0b1829;
    --canvas-grad-1: rgba(56, 189, 248, 0.13);
    --canvas-grad-2: rgba(45, 212, 191, 0.09);
    --canvas-grad-3: rgba(99, 102, 241, 0.11);

    --glass-bg: rgba(15, 27, 45, 0.76);
    --glass-bg-hover: rgba(23, 39, 64, 0.88);
    --glass-bg-soft: rgba(15, 27, 45, 0.58);
    --glass-border: rgba(255, 255, 255, 0.14);
    --glass-border-strong: rgba(255, 255, 255, 0.24);
    --glass-rim-top: rgba(255, 255, 255, 0.22);
    --glass-shadow: 0 12px 32px rgba(0, 0, 0, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.12);
    --glass-shadow-soft: 0 6px 20px rgba(0, 0, 0, 0.30), inset 0 1px 0 rgba(255, 255, 255, 0.10);

    --text-primary: #f4f8fc;
    --text-secondary: #cbd5e1;
    --text-muted: #94a3b8;

    --title-grad-top: #f8fbff;
    --title-grad-bottom: #cbd5e1;

    --accent: #38bdf8;
    --accent-hover: #7dd3fc;
    --accent-soft: rgba(56, 189, 248, 0.16);
    --accent-border: rgba(56, 189, 248, 0.38);

    --btn-bg: rgba(19, 34, 56, 0.78);
    --btn-bg-hover: rgba(29, 49, 78, 0.90);
    --btn-disabled-bg: rgba(15, 27, 45, 0.44);
    --btn-disabled-text: rgba(203, 213, 225, 0.48);
    --btn-disabled-border: rgba(255, 255, 255, 0.08);

    --chat-user-bg: rgba(20, 44, 72, 0.84);
    --chat-user-border: rgba(56, 189, 248, 0.28);
    --chat-assistant-bg: rgba(15, 27, 45, 0.80);
    --chat-assistant-border: rgba(255, 255, 255, 0.14);

    --input-bg: rgba(15, 27, 45, 0.88);
    --input-border: rgba(255, 255, 255, 0.20);
    --input-shadow: 0 10px 28px rgba(0, 0, 0, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.14);
    --input-submit-disabled-bg: rgba(255, 255, 255, 0.12);
    --input-submit-disabled-fg: #94a3b8;

    --textarea-bg: rgba(7, 17, 30, 0.72);
    --divider-line: rgba(255, 255, 255, 0.14);
    --logo-bg: linear-gradient(155deg, rgba(30, 52, 82, 0.82) 0%, rgba(15, 27, 45, 0.72) 100%);
    --logo-fill: rgba(56, 189, 248, 0.18);
    --scrollbar-thumb: rgba(255, 255, 255, 0.18);
    --scrollbar-thumb-hover: rgba(255, 255, 255, 0.30);
}
"""


def _detect_theme_mode():
    """Return 'dark' or 'light' based on Streamlit's active theme context."""
    try:
        theme = getattr(getattr(st, "context", None), "theme", None)
        if theme is not None:
            theme_type = getattr(theme, "type", None) or (
                theme.get("type") if isinstance(theme, dict) else None
            )
            if isinstance(theme_type, str) and theme_type.lower() == "dark":
                return "dark"
    except Exception:
        pass
    return "light"


def load_css():
    with open("assets/styles.css") as f:
        css = f.read()

    if _detect_theme_mode() == "dark":
        css = css + "\n" + _DARK_THEME_OVERRIDES

    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
