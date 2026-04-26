# Timetable Chatbot

A simple study timetable chatbot built with FastAPI and Google's Gemini API. The app collects a student's subjects, available study hours, session length, break length, and start time, then generates a clear daily study timetable.

## Features

- FastAPI backend with a `/ask_model` chatbot endpoint
- Gemini-powered timetable assistant
- Basic conversation memory while the server is running
- API key rotation when quota or rate limits are hit
- Static HTML chat interface

## Project Structure

```text
TTChatbot/
+-- agent1.py              # Timetable assistant logic and prompt
+-- gemini.py              # Gemini API client and key rotation
+-- main.py                # FastAPI application
+-- requirements.txt       # Python dependencies
+-- static/
|   +-- index.html         # Chat UI
+-- .env                   # Local API keys, not committed
```

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root:

   ```env
   GOOGLE_API_KEYS=your_google_api_key_here
   ```

   To use multiple keys for rotation, separate them with commas:

   ```env
   GOOGLE_API_KEYS=key_one,key_two,key_three
   ```

## Run The Backend

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

## Use The Chat UI

Open this file in a browser:

```text
static/index.html
```

The UI sends messages to:

```text
http://127.0.0.1:8000/ask_model
```

## API Endpoint

### `POST /ask_model`

Request:

```json
{
  "message": "I want to study math and science for 4 hours"
}
```

Response:

```json
{
  "response": "Great! How long would you like each study session to be?"
}
```

## Notes

- The chatbot memory is stored in memory only, so it resets when the server restarts.
- Keep `.env` private because it contains API keys.
- The backend expects the `google-genai` package and imports it with `from google import genai`.
