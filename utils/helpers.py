import streamlit as st
import streamlit.components.v1 as components

_DARK_THEME_OVERRIDES = """
:root:not([data-vta-theme="light"]) {
    color-scheme: dark;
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

_THEME_SYNC_SCRIPT = """
<script>
(function() {
  const parentWin = window.parent;
  const root = parentWin.document.documentElement;

  function detectMode() {
    try {
      // 1. Check Streamlit's explicit client-side theme choice in localStorage
      const ls = parentWin.localStorage;
      for (let i = 0; i < ls.length; i++) {
        const key = ls.key(i);
        if (key && key.indexOf("stActiveTheme") !== -1) {
          const raw = ls.getItem(key);
          if (!raw) continue;
          const parsed = JSON.parse(raw);
          const name = String((parsed && parsed.name) || "").toLowerCase();
          if (name.includes("dark")) return "dark";
          if (name.includes("light")) return "light";
          if (name.includes("system")) {
            return parentWin.matchMedia("(prefers-color-scheme: dark)").matches
              ? "dark"
              : "light";
          }
          // Custom theme base fallback
          const base = parsed && parsed.themeInput && parsed.themeInput.base;
          if (base === 1 || String(base).toLowerCase() === "dark") return "dark";
          if (base === 0 || String(base).toLowerCase() === "light") return "light";
        }
      }
    } catch (e) {}

    // 2. Fallback to system preference when no explicit choice is stored
    try {
      return parentWin.matchMedia("(prefers-color-scheme: dark)").matches
        ? "dark"
        : "light";
    } catch (e) {
      return "light";
    }
  }

  function applyTheme() {
    const mode = detectMode();
    if (root.getAttribute("data-vta-theme") !== mode) {
      root.setAttribute("data-vta-theme", mode);
    }
  }

  applyTheme();

  if (!parentWin.__vtaThemeWatcherInstalled) {
    parentWin.__vtaThemeWatcherInstalled = true;

    try {
      const mq = parentWin.matchMedia("(prefers-color-scheme: dark)");
      if (mq.addEventListener) mq.addEventListener("change", applyTheme);
      else if (mq.addListener) mq.addListener(applyTheme);
    } catch (e) {}

    parentWin.addEventListener("storage", applyTheme);

    // Lightweight poll catches same-tab localStorage updates from Streamlit's Settings menu
    parentWin.setInterval(applyTheme, 350);
  }
})();
</script>
"""


def _detect_theme_mode():
    """Return 'dark' or 'light' based on Streamlit's server-side theme context."""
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


def sync_theme():
    """Attach a lightweight client-side observer so System/Light/Dark switches instantly."""
    components.html(_THEME_SYNC_SCRIPT, height=0, width=0)


def load_css():
    with open("assets/styles.css") as f:
        css = f.read()

    if _detect_theme_mode() == "dark":
        css = css + "\n" + _DARK_THEME_OVERRIDES

    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
