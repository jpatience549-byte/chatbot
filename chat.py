import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

# Create OpenAI client
client = OpenAI(api_key=api_key)

# Store conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant."
    }
]

print("🤖 Chatbot Started")
print("Type 'exit' to quit.\n")

while True:
    user_message = input("You: ")

    if user_message.lower() == "exit":
        print("Bot: Goodbye!")
        break

    messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    response = client.responses.create(
        model="gpt-4o-mini",
        input=messages
    )

    bot_reply = response.output_text

    print(f"Bot: {bot_reply}\n")

    messages.append(
        {
            "role": "assistant",
            "content": bot_reply
        }
    )