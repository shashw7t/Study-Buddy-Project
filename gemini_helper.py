"""
Gemini API Helper — single reusable module for all AI features.
Every feature in the app calls generate_response() from here.
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

# Configure Gemini once on import
_api_key = os.getenv("GEMINI_API_KEY")
if _api_key and _api_key not in ("your_gemini_api_key_here", ""):
    genai.configure(api_key=_api_key)


def is_api_configured():
    """Check whether a real API key is present (not a placeholder)."""
    key = os.getenv("GEMINI_API_KEY", "")
    return bool(key) and key not in ("your_gemini_api_key_here", "")


def generate_response(prompt, max_tokens=8192):
    """
    Send a prompt to Gemini and return the text response.
    Raises a friendly RuntimeError on failure so callers can show a message.
    """
    if not is_api_configured():
        raise RuntimeError(
            "Gemini API key not found or still set to the placeholder. "
            "Please add your real key to the .env file."
        )

    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                max_output_tokens=max_tokens,
                temperature=0.7,
            ),
        )
        return response.text
    except Exception as e:
        raise RuntimeError(f"Gemini API error: {e}")
