"""Project 01 — Your first LLM API call.

This is the smallest possible "AI program": it talks to an LLM (DeepSeek,
which speaks the same API as OpenAI) and prints a structured answer.

Run it with:
    .venv/bin/python main.py

Read NOTES.md line by line — every line here is explained there.
"""
import json
import os

from dotenv import load_dotenv
from openai import OpenAI

# 1. Load the secret key from .env (never hard-code secrets in code)
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")

# 2. Point the OpenAI client at DeepSeek's API
client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com",
)

# 3. Send a chat request: a "system" instruction + a "user" question
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful AI tutor. Reply in clear, simple English.",
        },
        {
            "role": "user",
            "content": "In 2 sentences, explain what a 'token' is when talking to an LLM.",
        },
    ],
    temperature=0.7,
)

# 4. Print the model's reply, plus a peek at the raw data
answer = response.choices[0].message.content
usage = response.usage

print("=== THE ANSWER ===")
print(answer)
print("\n=== BEHIND THE SCENES (raw usage) ===")
print(json.dumps(
    {"prompt_tokens": usage.prompt_tokens,
     "completion_tokens": usage.completion_tokens},
    indent=2,
))
