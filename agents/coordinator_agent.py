import random
import ollama

people_count = random.randint(10, 60)

def evaluate_store(count):

    if count < 15:
        return "Low Traffic"

    elif count < 35:
        return "Moderate Traffic"

    return "High Congestion"

status = evaluate_store(people_count)

prompt = f"""
Store status: {status}
Crowd count: {people_count}

Generate:
- operational insight
- recommended action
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

print(f"\nStore Status: {status}")
print(f"Crowd Count: {people_count}\n")

print(response["message"]["content"])