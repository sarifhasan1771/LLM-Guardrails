"""
Gemini service module for the LLM Guardrails Workshop.
Handles communication with Google's Gemini API via google-genai.
"""
from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_response(prompt: str) -> str:
    """Send a validated prompt to Gemini and return the response text."""
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
    )
    return response.text or ""
