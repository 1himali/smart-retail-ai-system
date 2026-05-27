import ollama
import random

people_count = random.randint(10, 60)

prompt = f"""
The current retail crowd count is {people_count}.

If the crowd level is high, generate:
- a congestion warning
- operational recommendation
- staffing suggestion

Keep response short.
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

print(f"\nCrowd Count: {people_count}\n")

print(response["message"]["content"])