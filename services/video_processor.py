import math
import os
import tempfile
import speech_recognition as sr
from moviepy.editor import VideoFileClip

CHUNK_DURATION_SECONDS = 45.0


def extract_video_text(uploaded_video_file, on_warning=None):
    """
    Saves video bytes to unique temp files, extracts the audio stream as a .wav file,
    and transcribes in 45-second chunks using SpeechRecognition.
    """
    video_path = None
    audio_path = None
    video_clip = None

    try:
        # 1. Create unique temporary files for concurrent sessions
        with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as tmp_vid:
            tmp_vid.write(uploaded_video_file.read())
            video_path = tmp_vid.name

        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp_aud:
            audio_path = tmp_aud.name

        # 2. Extract the audio track via MoviePy
        video_clip = VideoFileClip(video_path)
        if video_clip.audio is None:
            return "Error: The uploaded video file does not contain an active audio stream track."

        total_duration = float(video_clip.duration or 0.0)
        video_clip.audio.write_audiofile(audio_path, logger=None)
        video_clip.close()
        video_clip = None

        # 3. Transcribe spoken words in 45-second chunks
        recognizer = sr.Recognizer()
        transcript_parts = []
        skipped_chunks = 0

        with sr.AudioFile(audio_path) as source:
            audio_duration = float(getattr(source, "DURATION", 0.0) or total_duration)
            if audio_duration <= 0:
                audio_data = recognizer.record(source)
                try:
                    transcript_parts.append(recognizer.recognize_google(audio_data))
                except sr.UnknownValueError:
                    skipped_chunks += 1
            else:
                num_chunks = max(1, math.ceil(audio_duration / CHUNK_DURATION_SECONDS))
                for idx in range(num_chunks):
                    offset = idx * CHUNK_DURATION_SECONDS
                    audio_data = recognizer.record(
                        source,
                        offset=offset,
                        duration=CHUNK_DURATION_SECONDS,
                    )
                    try:
                        chunk_text = recognizer.recognize_google(audio_data).strip()
                        if chunk_text:
                            transcript_parts.append(chunk_text)
                    except sr.UnknownValueError:
                        skipped_chunks += 1

        if not transcript_parts:
            return "Error: Speech recognition engine could not understand the audio track dialogue."

        if skipped_chunks > 0 and callable(on_warning):
            on_warning(
                f"Skipped {skipped_chunks} unclear audio chunk(s) during video transcription."
            )

        return " ".join(transcript_parts)

    except sr.RequestError as e:
        return f"Error: Transcription service unreachable; {str(e)}"
    except Exception as e:
        return f"Error processing video file elements: {str(e)}"
    finally:
        if video_clip is not None:
            try:
                video_clip.close()
            except Exception:
                pass
        for path in (video_path, audio_path):
            if path and os.path.exists(path):
                try:
                    os.remove(path)
                except Exception:
                    pass
