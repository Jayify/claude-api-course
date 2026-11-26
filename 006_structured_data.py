from dotenv import load_dotenv
from anthropic import Anthropic
import json


# Setup
load_dotenv()


# Create API client
client = Anthropic()
model = "claude-haiku-4-5-20251001"


# Helper functions
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)


# Main request
def chat(messages, stop_sequences=[]):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "stop_sequences": stop_sequences # Add as param? Or handle manually with streaming? Tutorial unclear
    }

    if stop_sequences:
            params["stop_sequences"] = stop_sequences

    message = client.messages.create(**params);
    return message.content[0].text


messages = []

add_user_message(messages, "Generate a very short event bridge rule as json")
add_assistant_message(messages, "```json") # Make Claude think it has already started the code block 
                                           # Can prefill with something like "Here are all commands in a single block without comments:\n```bash"

text = chat(messages, stop_sequences=["```"]) # Stops response when code block is closed 

# Clean up and parse the JSON
clean_json = json.loads(text.strip())

print(clean_json)