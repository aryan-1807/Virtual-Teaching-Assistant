import streamlit as st
import streamlit.components.v1 as components

_DARK_THEME_OVERRIDES = """
:root:not([data-vta-theme="light"]) {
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
    --text-secondary: #cbd5e1;
    --text-muted: #94a3b8;

    --title-grad-top: #f8fafc;
    --title-grad-bottom: #cbd5e1;

    --accent: #38bdf8;
    --accent-hover: #7dd3fc;
    --accent-soft: rgba(56, 189, 248, 0.16);
    --accent-border: rgba(56, 189, 248, 0.38);

    --btn-bg: rgba(21, 31, 52, 0.82);
    --btn-bg-hover: rgba(31, 45, 74, 0.92);
    --btn-disabled-bg: rgba(17, 25, 42, 0.48);
    --btn-disabled-text: rgba(203, 213, 225, 0.46);
    --btn-disabled-border: rgba(255, 255, 255, 0.08);

    --chat-user-bg: rgba(23, 41, 68, 0.86);
    --chat-user-border: rgba(56, 189, 248, 0.28);
    --chat-assistant-bg: rgba(17, 25, 42, 0.84);
    --chat-assistant-border: rgba(255, 255, 255, 0.13);

    --input-bg: rgba(17, 25, 42, 0.90);
    --input-border: rgba(255, 255, 255, 0.18);
    --input-shadow: 0 10px 28px rgba(0, 0, 0, 0.44), inset 0 1px 0 rgba(255, 255, 255, 0.12);
    --input-submit-disabled-bg: rgba(255, 255, 255, 0.12);
    --input-submit-disabled-fg: #94a3b8;

    --textarea-bg: rgba(9, 13, 22, 0.76);
    --divider-line: rgba(255, 255, 255, 0.13);
    --logo-bg: linear-gradient(155deg, rgba(28, 41, 68, 0.88) 0%, rgba(17, 25, 42, 0.78) 100%);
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

  function isDarkHex(hex) {
    if (!hex || typeof hex !== "string") return null;
    const h = hex.trim().replace("#", "");
    if (!/^[0-9a-fA-F]{6}$/.test(h)) return null;
    const r = parseInt(h.slice(0, 2), 16);
    const g = parseInt(h.slice(2, 4), 16);
    const b = parseInt(h.slice(4, 6), 16);
    return (0.299 * r + 0.587 * g + 0.114 * b) < 128;
  }

  function detectMode() {
    // 1. Check Streamlit's explicit client-side theme choice in localStorage
    try {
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
          const ti = parsed && parsed.themeInput;
          if (ti) {
            if (ti.base === 1 || String(ti.base).toLowerCase() === "dark") return "dark";
            if (ti.base === 0 || String(ti.base).toLowerCase() === "light") return "light";
            const bgDark = isDarkHex(ti.backgroundColor);
            if (bgDark !== null) return bgDark ? "dark" : "light";
          }
        }
      }
    } catch (e) {}

    // 2. Check data-theme attribute if set by Streamlit
    try {
      const attr = String(root.getAttribute("data-theme") || "").toLowerCase();
      if (attr.includes("dark")) return "dark";
      if (attr.includes("light")) return "light";
    } catch (e) {}

    // 3. Fallback to OS color-scheme preference (System default)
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
      root.style.colorScheme = mode;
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
    parentWin.setInterval(applyTheme, 300);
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
