# gemini.py

import google.generativeai as genai
import os
from dotenv import load_dotenv
import threading

# Load environment variables
load_dotenv()

# Load multiple API keys
keys_string = os.getenv("GOOGLE_API_KEYS")

if not keys_string:
    raise ValueError("GOOGLE_API_KEYS not found in .env file.")

API_KEYS = [key.strip() for key in keys_string.split(",") if key.strip()]

if not API_KEYS:
    raise ValueError("No valid API keys found in GOOGLE_API_KEYS.")

# Thread-safe key index
lock = threading.Lock()
current_key_index = 0


def configure_model():
    """Configure model with current API key."""
    genai.configure(api_key=API_KEYS[current_key_index])
    return genai.GenerativeModel("gemini-2.5-flash")


model = configure_model()


def switch_key():
    """Switch to next API key."""
    global current_key_index, model

    with lock:
        current_key_index = (current_key_index + 1) % len(API_KEYS)
        print(f"🔄 Switching to API key index: {current_key_index}")
        model = configure_model()


def get_gemini_response(prompt: str) -> str:
    """
    Sends prompt to Gemini.
    Automatically rotates API keys if rate limit is hit.
    """

    attempts = len(API_KEYS)

    for attempt in range(attempts):
        try:
            response = model.generate_content(prompt)
            return response.text

        except Exception as e:
            error_message = str(e)

            # Detect rate limit error
            if "429" in error_message or "quota" in error_message.lower():
                print("⚠️ Rate limit hit. Rotating API key...")
                switch_key()
            else:
                return f"Error: {error_message}"

    return "All API keys have hit their rate limits. Please try again later."