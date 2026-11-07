"""
Aira Sovereign AI Gateway - Official OpenAI SDK Integration
Drop-in replacement for OpenAI API. No paid API key required!
"""

from openai import OpenAI

# Connect to Aira Sovereign Cloud Gateway
client = OpenAI(
    base_url="https://airaai-8ibs.onrender.com/v1",
    api_key="none" # Zero paid keys required!
)

response = client.chat.completions.create(
    model="aira-3-coder",
    messages=[
        {"role": "user", "content": "Write a clean Python script to parse and validate IP addresses without using regex."}
    ]
)

print("\n--- Aira Coder Output ---")
print(response.choices[0].message.content)
