import ollama

crowd_count = 45

prompt = f"""
The store crowd count is currently {crowd_count}.

Generate a short operational alert.
"""

response = ollama.chat(
    model="llama3",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print(response["message"]["content"])