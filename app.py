import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(override=True)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        temperature=0.0,
        system_instruction=(
            "You are a concise terminal chatbot. Reply in plain text only, "
            "never use markdown symbols like ** or *. "
            "For definitions, write 3 short lines (around 40 characters per line). "
            "For list questions, give only numbered short items (e.g., 1. AI chatbots) "
            "with no extra explanation."
        )
    )
)

print("=" * 42)
print("     PYTHON AI CHATBOT")
print("=" * 42)

name = input("\nEnter your name: ")

print(f"\nWelcome {name}!")
print("Ask me anything. Type 'exit' to quit.")

while True:
    user_input = input(f"\n{name}: ")

    if user_input.strip().lower() == "exit":
        print("\nThank you for using the chatbot!")
        break

    response = chat.send_message(user_input)
    print(f"\nAI:\n{response.text.strip()}")