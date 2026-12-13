import io
import re
from gtts import gTTS
import streamlit as st

MAX_TTS_CHARS = 3000


def _truncate_at_sentence(text, limit=MAX_TTS_CHARS):
    """Trim text to at most `limit` characters, preferring a sentence boundary."""
    if len(text) <= limit:
        return text, False

    window = text[:limit]
    match = None
    for m in re.finditer(r"[.!?](?:\s|$)|\n+", window):
        match = m

    if match and match.end() >= limit // 2:
        trimmed = window[: match.end()].strip()
    else:
        last_space = window.rfind(" ")
        trimmed = window[:last_space].strip() if last_space > 0 else window.strip()

    return trimmed, True


def speak_text(raw_text):
    """
    Compiles raw markdown strings into clean audio file memory bytes for immediate playback.
    """
    try:
        # Strip only markdown blockquote markers at line starts (preserve '>' in normal text)
        clean_text = re.sub(r"^\s*>\s?", "", raw_text, flags=re.MULTILINE)
        clean_text = clean_text.replace("**", "").replace("- ", "").replace("###", "").strip()

        clean_text, was_shortened = _truncate_at_sentence(clean_text, MAX_TTS_CHARS)
        if was_shortened:
            st.caption(
                f"Audio was shortened to the first {MAX_TTS_CHARS} characters for faster playback."
            )

        tts = gTTS(text=clean_text, lang="en", slow=False)
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)

        # Render the audio widget instantly with autoplay
        st.audio(fp, format="audio/mp3", autoplay=True)
        return True
    except Exception as e:
        st.error(f"Text-to-Speech generation timed out: {str(e)}")
        return False
