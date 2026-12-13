import json
import os
import sys
import tempfile
from pathlib import Path
from openai import OpenAI
from load_chat import *
from request import *

# Variables
DEFAULT_BASE_URL = "http://127.0.0.1:8080/v1"
DEFAULT_MODEL = "local-model"
DEFAULT_SYSTEM_PROMPT = "You are a helpful AI assistant."
HISTORY = "converted.json"

# Load the messages
messages = load_chat_messages(HISTORY)

print(f"Chat {HISTORY}")
print("-"*30)

while 1:
    try:
        user_input = str(input("> "))

        # Exit
        if user_input.strip().lower() in ("exit", "quit"):
            break

        # Append to messages
        messages.append({"role": "user", "content": user_input})

        # Send request to the URL and generate response
        reply = call_ai(
            messages=messages,
            system_prompt=DEFAULT_SYSTEM_PROMPT,
            base_url=DEFAULT_BASE_URL,
            model=DEFAULT_MODEL,
            reasoning_effort="high",
            temperature=1,
            max_tokens=None
        )

        # Print out the reply
        print(f"AI: {reply}")

        # Append to messages
        messages.append({"role": "assistant", "content": reply})

    # Exit
    except (KeyboardInterrupt, EOFError):
        print("\nExiting...")
        
    # After exit save conversation
    finally:
        save_chat_messages(messages, HISTORY)
        print(f"Conversation saved to {HISTORY}")