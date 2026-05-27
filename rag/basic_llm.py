import ollama

response = ollama.chat(
    model="llama3",
    messages=[
        {
            "role": "user",
            "content": "Explain why crowd analytics matter in retail."
        }
    ]
)

print(response["message"]["content"])