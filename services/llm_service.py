import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors
from utils.prompts import (
    LEVEL_GUIDELINES,
    get_qa_prompt,
    get_summarize_prompt,
    get_mcq_prompt,
    get_flashcard_prompt,
)

load_dotenv()

REQUEST_TIMEOUT_MS = 60_000


def _build_client():
    try:
        from google.genai import types
        return genai.Client(http_options=types.HttpOptions(timeout=REQUEST_TIMEOUT_MS))
    except Exception:
        return genai.Client()


# Initialize the official Gemini client instance globally
client = _build_client()


def ask_gemini(question, context, level="Intermediate", task_type="QA"):
    guideline = LEVEL_GUIDELINES.get(level, LEVEL_GUIDELINES["Intermediate"])

    # Determine prompt layout strategy based on active mode
    if task_type == "SUMMARIZE":
        prompt = get_summarize_prompt(context, guideline, level)
    elif task_type == "MCQ":
        prompt = get_mcq_prompt(context, guideline, level)
    elif task_type == "FLASHCARD":
        prompt = get_flashcard_prompt(context, guideline, level)
    else:
        prompt = get_qa_prompt(context, question, guideline, level)

    # Try the request up to 3 times to handle temporary 429/5xx errors seamlessly
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )

            if not response.text:
                return "Error: Empty text payload returned from Gemini architecture."

            return response.text.strip()

        except errors.APIError as e:
            code = getattr(e, "code", None)
            if code == 429:
                if attempt < 2:
                    time.sleep(4)
                    continue
                return "⚠️ **Gemini API Free Tier Limit Exceeded.** Please pause for 60 seconds before resubmitting."
            if isinstance(code, int) and 500 <= code < 600:
                if attempt < 2:
                    time.sleep(2)
                    continue
                return f"⚠️ **Gemini service is temporarily unavailable (HTTP {code}).** Please try again in a moment."
            return f"Gemini API Error ({code}): {getattr(e, 'message', str(e))}"
        except TimeoutError:
            return "⚠️ **Request timed out.** Please try again in a moment."
        except Exception as e:
            if "timeout" in str(e).lower():
                return "⚠️ **Request timed out.** Please try again in a moment."
            return f"Unexpected error: {str(e)}"
