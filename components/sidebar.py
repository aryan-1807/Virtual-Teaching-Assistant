import html
import streamlit as st
from components.uploader import render_uploaders


def render_sidebar():
    st.markdown("<div class='glass-panel-title'>📜 Chat History</div>", unsafe_allow_html=True)

    # Render active list elements with multi-schema structural safety guards
    rendered_items = []
    if "chat_history" in st.session_state and st.session_state.chat_history:
        for item in reversed(st.session_state.chat_history):
            # Guard check: Ensure item is a dictionary before reading keys
            if isinstance(item, dict):
                # Fallback extraction to read safely from BOTH old and new data schemas
                role = item.get("role")
                content = item.get("content") or item.get("query") or "Action Trigger"

                # Only display user questions to keep history clean
                if role == "user" or "role" not in item:
                    preview_text = str(content).strip()
                    if len(preview_text) > 32:
                        preview_text = preview_text[:32] + "..."
                    rendered_items.append(html.escape(preview_text))

    if rendered_items:
        items_html = "".join(
            f"<div class='glass-history-item'>💬 {text}</div>" for text in rendered_items
        )
        st.markdown(f"<div class='glass-history-list'>{items_html}</div>", unsafe_allow_html=True)
    else:
        st.markdown(
            "<div class='glass-history-empty'>No active history items saved in this session.</div>",
            unsafe_allow_html=True,
        )

    st.divider()

    # Return exactly 4 items
    image, pdf, handdrawn, video = render_uploaders()
    return image, pdf, handdrawn, video
