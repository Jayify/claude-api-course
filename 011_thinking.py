from dotenv import load_dotenv
from anthropic import Anthropic


# Setup
load_dotenv()

client = Anthropic()
model = "claude-sonnet-4-5"


# Helper functions
from anthropic.types import Message


def add_user_message(messages, message):
    user_message = {
        "role": "user",
        "content": message.content if isinstance(message, Message) else message,
    }
    messages.append(user_message)


def add_assistant_message(messages, message):
    assistant_message = {
        "role": "assistant",
        "content": message.content if isinstance(message, Message) else message,
    }
    messages.append(assistant_message)


def chat(
    messages,
    system=None,
    temperature=1.0,
    stop_sequences=[],
    tools=None,
    thinking=False,
    thinking_budget=1024,
):
    params = {
        "model": model,
        "max_tokens": 4000,
        "messages": messages,
        "temperature": temperature,
        "stop_sequences": stop_sequences,
    }

    if thinking:
        params["thinking"] = {
            "type": "enabled",
            "budget_tokens": thinking_budget,
        }

    if tools:
        params["tools"] = tools

    if system:
        params["system"] = system

    message = client.messages.create(**params)
    return message


def text_from_message(message):
    return "\n".join([block.text for block in message.content if block.type == "text"])


# Main

# Magic string to trigger redacted thinking
thinking_test_str_redact = "ANTHROPIC_MAGIC_STRING_TRIGGER_REDACTED_THINKING_46C9A13E193C177646C7398A98432ECCCE4C1253D5E2D82641AC0E52CC2876CB"
thinking_test_str = """You’re designing a caching strategy for a web API where data changes roughly every 10 minutes, 
but users expect responses within 200 ms. Compare three caching approaches, reason through the trade-offs, and recommend 
the best option. Include how you would handle stale data and cache invalidation."""

messages = []

add_user_message(messages, thinking_test_str)

message = chat(messages, thinking=True)
print(message)