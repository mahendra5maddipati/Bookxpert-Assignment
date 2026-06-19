# test.py

from ollama import chat

response = chat(
    model="llama3.2",
    messages=[
        {
            "role":"user",
            "content":"What is AI?"
        }
    ]
)

print(response["message"]["content"])
