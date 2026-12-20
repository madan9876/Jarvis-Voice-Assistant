from openai import OpenAI
from config.config import OPENAI_API_KEY

name = "jarvis"

client = OpenAI(api_key=OPENAI_API_KEY)


def ask_ai(prompt):

    response = client.responses.create(
        model="gpt-5-nano",
        input=[
            {
                "role": "system",
                "content": f"""
You are {name}, a voice assistant.

Rules:
- Answer naturally.
- Keep answers under 50 words.
- Be direct.
- Don't use markdown.
- Don't explain unless asked.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.output_text.strip()