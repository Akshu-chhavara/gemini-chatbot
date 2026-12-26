
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Please add it to your .env file.")

client = genai.Client(api_key=api_key)

print("Gemini Chatbot ready. Type 'exit' to stop.")

while True:
    user_input = input("\nYou: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Goodbye!")
        break

    if not user_input:
        continue

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_input,
        )
        print(f"\nBot: {response.text}")
    except Exception as error:
        print(f"\nError: {error}")


Paste ho jaye to photo bhej.
