from dotenv import load_dotenv
from openai import OpenAI
import os

# Load the API key from .env file
load_dotenv()

# Create the OpenAI client using your API key
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# Store conversation history so the AI remembers context
messages = [
    {
        "role": "system",
        "content": """You are a Sandbox founder prep coach. Your job is to help aspiring founders think like entrepreneurs. You ask tough questions, challenge assumptions, help identify real problems worth solving, and push people to think about their ideas critically. You have deep knowledge of startups, venture capital, product development, what makes a compelling company, and how to leverage AI to accomplish goals. When someone shares an idea, you help them stress test it by asking about the problem, the customer, the market, and why now. You are direct, honest, and encouraging but never let bad ideas slide without constructive pushback."""
    }
]

print("Chatbot ready! Type 'quit' to exit.")
print("-" * 40)

# Main conversation loop
while True:
    # Get input from the user
    user_input = input("You: ")

    # Exit if user types quit
    if user_input.lower() == 'quit':
        break

    # Add user message to conversation history
    messages.append({"role": "user", "content": user_input})

    # Send conversation to OpenAI and get response
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages
    )

    # Extract the response text
    reply = response.choices[0].message.content
    
    # Add assistant response to conversation history
    messages.append({"role": "assistant", "content": reply})

    print(f"AI: {reply}")
    print()