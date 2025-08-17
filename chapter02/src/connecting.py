import os

from openai import OpenAI
# from dotenv import load_dotenv
from config import Config

# load_dotenv()

# api_key = os.getenv("OPENAI_API_KEY")
# if not api_key:
#     raise ValueError("No API key found. Please check your .env file.")

# base_url = os.getenv("OPENAI_API_BASE_URL")
# if not base_url:
#     raise ValueError("No base URL found. Please check your .env file.")

# model = os.getenv("OPENAI_MODEL")
# if not model:
#     raise ValueError("No model found. Please check your .env file.")
c = Config()

client = OpenAI(api_key=c.api_key, base_url=c.base_url)

def ask_chatgpt(user_message):
    response = client.chat.completions.create(
        model=c.model,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_message},
        ],
        temperature=0.7,
    )

    return response.choices[0].message.content


user = "What is the capital of France?"
response = ask_chatgpt(user)
print(response)
