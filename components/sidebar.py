import streamlit as st
from components.uploader import render_uploaders
from components.complexity_selector import render_complexity


def render_sidebar():
    with st.sidebar:
        st.subheader("📁 Study Source")
        image, pdf, handdrawn, video = render_uploaders()

        st.divider()

        st.subheader("🎚️ Complexity")
        level = render_complexity()

        st.divider()

        st.subheader("📜 Chat History")
        if "chat_history" in st.session_state and st.session_state.chat_history:
            for item in reversed(st.session_state.chat_history):
                if isinstance(item, dict):
                    role = item.get("role")
                    content = item.get("content") or item.get("query") or "Action Trigger"
                    if role == "user" or "role" not in item:
                        preview_text = str(content).strip()
                        if len(preview_text) > 32:
                            preview_text = preview_text[:32] + "..."
                        st.caption(f"💬 {preview_text}")
        else:
            st.caption("No active history items saved in this session.")

    return image, pdf, handdrawn, video, level
