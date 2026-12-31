"""AMO AI Brain - Gemini connection."""

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")


def ask_amo(question: str) -> str:
    """Send a question to Gemini and return AMO's answer."""

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "AMO Error: API key is not configured."

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model=MODEL,
            contents=(
                "You are AMO, a helpful personal AI assistant. "
                "Understand Hindi and English. Reply naturally "
                "in the language used by the user.\n\n"
                f"User: {question}"
            ),
        )

        return response.text or "AMO could not generate a response."

    except Exception:
        return "AMO Error: AI connection failed. Please try again."


if __name__ == "__main__":
    print("AMO AI Brain is ready.")

    while True:
        question = input("\nYou: ").strip()

        if question.lower() in ("exit", "quit", "band karo"):
            print("AMO: Goodbye!")
            break

        if question:
            print("\nAMO:", ask_amo(question))
