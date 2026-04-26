import os
import threading

from dotenv import load_dotenv
from google import genai

load_dotenv()

keys_string = os.getenv("GOOGLE_API_KEYS")

if not keys_string:
    raise ValueError("GOOGLE_API_KEYS not found in .env file.")

API_KEYS = [key.strip() for key in keys_string.split(",") if key.strip()]

if not API_KEYS:
    raise ValueError("No valid API keys found in GOOGLE_API_KEYS.")

lock = threading.Lock()
current_key_index = 0


def configure_client():
    """Create a Gemini client with the current API key."""
    return genai.Client(api_key=API_KEYS[current_key_index])


client = configure_client()


def switch_key():
    """Switch to the next API key."""
    global current_key_index, client

    with lock:
        current_key_index = (current_key_index + 1) % len(API_KEYS)
        print(f"Switching to API key index: {current_key_index}")
        client = configure_client()


def get_gemini_response(prompt: str) -> str:
    """
    Send a prompt to Gemini and rotate API keys if a quota limit is hit.
    """
    attempts = len(API_KEYS)

    for _ in range(attempts):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            return response.text or ""

        except Exception as e:
            error_message = str(e)

            if "429" in error_message or "quota" in error_message.lower():
                print("Rate limit hit. Rotating API key...")
                switch_key()
            else:
                return f"Error: {error_message}"

    return "All API keys have hit their rate limits. Please try again later."
