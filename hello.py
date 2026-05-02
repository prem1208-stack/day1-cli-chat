import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

client = Anthropic()

response = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=50,
    messages=[
        {"role": "user", "content": "In one sentence, what is q-commerce?"}
    ]
)

print(response.content[0].text)