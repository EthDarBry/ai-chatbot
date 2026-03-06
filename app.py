from flask import Flask, request, jsonify, render_template, session
from dotenv import load_dotenv
from openai import OpenAI
import os

# Load environment variables from .env file (OPENAI_API_KEY)
load_dotenv()

app = Flask(__name__)

# Secret key required by Flask to sign session cookies — keep this private in production
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'dev-secret-change-in-production')

# Initialize the OpenAI client with the API key from .env
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# The system prompt that defines the AI's persona and behavior
SYSTEM_PROMPT = """You are a Sandbox founder prep coach. Your job is to help aspiring founders think like entrepreneurs. You ask tough questions, challenge assumptions, help identify real problems worth solving, and push people to think about their ideas critically. You have deep knowledge of startups, venture capital, product development, what makes a compelling company, and how to leverage AI to accomplish goals. When someone shares an idea, you help them stress test it by asking about the problem, the customer, the market, and why now. You are direct, honest, and encouraging but never let bad ideas slide without constructive pushback."""


@app.route('/')
def index():
    """Serve the main chat page and initialize a fresh conversation history in the session."""
    # Reset conversation history to just the system prompt each time the page loads
    session['messages'] = [
        {'role': 'system', 'content': SYSTEM_PROMPT}
    ]
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    """
    Receive a user message via JSON POST, append it to the session's conversation
    history, call the OpenAI API, store the reply, and return it as JSON.
    """
    data = request.get_json()
    user_message = data.get('message', '').strip()

    # Reject empty messages
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400

    # Retrieve the ongoing conversation from the session
    messages = session.get('messages', [{'role': 'system', 'content': SYSTEM_PROMPT}])

    # Append the new user turn
    messages.append({'role': 'user', 'content': user_message})

    # Call the OpenAI Chat Completions API with the full history
    response = client.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=messages
    )

    # Pull the assistant's reply text out of the response object
    reply = response.choices[0].message.content

    # Append the assistant's reply so it's part of the next request's context
    messages.append({'role': 'assistant', 'content': reply})

    # Persist the updated history back into the session
    session['messages'] = messages

    return jsonify({'reply': reply})


if __name__ == '__main__':
    # debug=True auto-reloads the server on code changes (disable in production)
    app.run(debug=True, port=3000)
