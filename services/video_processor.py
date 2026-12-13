import os
import tempfile
import speech_recognition as sr
from moviepy.editor import VideoFileClip


def extract_video_text(uploaded_video_file):
    """
    Saves video bytes to unique temp files, extracts the audio stream as a .wav file,
    and runs a speech-to-text transcription pass.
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

        video_clip.audio.write_audiofile(audio_path, logger=None)
        video_clip.close()
        video_clip = None

        # 3. Transcribe spoken words to text using SpeechRecognition
        recognizer = sr.Recognizer()
        with sr.AudioFile(audio_path) as source:
            audio_data = recognizer.record(source)

        transcribed_text = recognizer.recognize_google(audio_data)
        return transcribed_text

    except sr.UnknownValueError:
        return "Error: Speech recognition engine could not understand the audio track dialogue."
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
