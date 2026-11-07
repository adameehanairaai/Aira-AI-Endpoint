"""
Aira Sovereign AI Gateway - Python Requests Quickstart (Zero External SDKs)
Base URL: https://airaai-8ibs.onrender.com/v1
"""

import requests

API_URL = "https://airaai-8ibs.onrender.com/v1/chat/completions"

headers = {
    "Content-Type": "application/json"
}

payload = {
    "model": "aira-3-ultra", # Options: aira-3-ultra, aira-3-coder, aira-sec, aira-3-flash, aira-auto
    "messages": [
        {"role": "user", "content": "Explain the architectural difference between Monolithic and Microkernel OS designs."}
    ],
    "temperature": 0.7
}

print(f"Connecting to Aira Sovereign Gateway [{API_URL}]...")
response = requests.post(API_URL, json=payload, headers=headers)

if response.status_code == 200:
    data = response.json()
    print("\n--- Aira AI Response ---")
    print(data["choices"][0]["message"]["content"])
else:
    print(f"Error ({response.status_code}): {response.text}")
