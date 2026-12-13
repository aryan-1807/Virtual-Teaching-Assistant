import streamlit as st
import streamlit.components.v1 as components

_DARK_THEME_OVERRIDES = """
:root {
    color-scheme: dark;
    --canvas-bg: #090d16;
    --canvas-mid: #0b111e;
    --canvas-end: #0d1424;
    --canvas-glow-1: rgba(56, 189, 248, 0.09);
    --canvas-glow-2: rgba(99, 102, 241, 0.10);

    --glass-bg: rgba(17, 25, 42, 0.82);
    --glass-bg-hover: rgba(24, 35, 58, 0.90);
    --glass-bg-soft: rgba(17, 25, 42, 0.64);
    --glass-border: rgba(255, 255, 255, 0.13);
    --glass-border-strong: rgba(255, 255, 255, 0.22);
    --glass-rim-top: rgba(255, 255, 255, 0.20);
    --glass-shadow: 0 14px 34px rgba(0, 0, 0, 0.44), inset 0 1px 0 rgba(255, 255, 255, 0.11);
    --glass-shadow-soft: 0 6px 20px rgba(0, 0, 0, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.09);

    --text-primary: #f8fafc;
    --text-secondary: #dbe4f0;
    --text-muted: #b4c0d3;

    --title-grad-top: #f8fafc;
    --title-grad-bottom: #dbe4f0;

    --accent: #38bdf8;
    --accent-hover: #7dd3fc;
    --accent-soft: rgba(56, 189, 248, 0.16);
    --accent-border: rgba(56, 189, 248, 0.38);

    --btn-bg: rgba(21, 31, 52, 0.82);
    --btn-bg-hover: rgba(31, 45, 74, 0.92);
    --btn-disabled-bg: rgba(17, 25, 42, 0.56);
    --btn-disabled-text: rgba(219, 228, 240, 0.70);
    --btn-disabled-border: rgba(255, 255, 255, 0.12);

    --chat-user-bg: rgba(23, 41, 68, 0.86);
    --chat-user-border: rgba(56, 189, 248, 0.28);
    --chat-assistant-bg: rgba(17, 25, 42, 0.84);
    --chat-assistant-border: rgba(255, 255, 255, 0.13);

    --input-bg: rgba(17, 25, 42, 0.90);
    --input-border: rgba(255, 255, 255, 0.18);
    --input-shadow: 0 10px 28px rgba(0, 0, 0, 0.44), inset 0 1px 0 rgba(255, 255, 255, 0.12);
    --input-submit-disabled-bg: rgba(255, 255, 255, 0.14);
    --input-submit-disabled-fg: #b4c0d3;

    --textarea-bg: rgba(9, 13, 22, 0.76);
    --divider-line: rgba(255, 255, 255, 0.13);
    --logo-bg: linear-gradient(155deg, rgba(28, 41, 68, 0.88) 0%, rgba(17, 25, 42, 0.78) 100%);
    --logo-fill: rgba(56, 189, 248, 0.18);
    --scrollbar-thumb: rgba(255, 255, 255, 0.18);
    --scrollbar-thumb-hover: rgba(255, 255, 255, 0.30);
}
"""


def default_dark():
    """Return True if Streamlit's theme context reports dark mode, else True."""
    try:
        return st.context.theme.type == "dark"
    except Exception:
        return True


def is_dark():
    """Initialize and return the user's explicit dark mode toggle state."""
    if "vta_dark" not in st.session_state:
        st.session_state.vta_dark = default_dark()
    return bool(st.session_state.vta_dark)


def sync_theme():
    """Set data-vta-theme and colorScheme on the parent document root."""
    mode = "dark" if is_dark() else "light"
    components.html(
        f"""
        <script>
        (function() {{
          const root = window.parent.document.documentElement;
          root.setAttribute("data-vta-theme", "{mode}");
          root.style.colorScheme = "{mode}";
        }})();
        </script>
        """,
        height=0,
        width=0,
    )


def load_css():
    with open("assets/styles.css") as f:
        css = f.read()

    if is_dark():
        css = css + "\n" + _DARK_THEME_OVERRIDES

    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
