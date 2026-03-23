from dotenv import load_dotenv
import os
from openai import OpenAI

# Load .env file
load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("API key not found. Check your .env file")

client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

def generate_answer(query, context_list):
    context = "\n".join(context_list)

    if context_list:
        prompt = f"""
You are a personal AI assistant.

Use the provided memories ONLY if they are relevant.
If not relevant, ignore them.

Answer the user's question clearly.

User Query:
{query}

Memories:
{context}

Answer:
"""
    else:
        prompt = f"""
You are a knowledgeable AI assistant.

Answer the question using general knowledge.

User Query:
{query}

Answer:
"""

    response = client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()