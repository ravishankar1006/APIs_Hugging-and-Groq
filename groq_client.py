import os
import sys
from groq import Groq

MODEL = "llama-3.3-70b-versatile"

api_key = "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"

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is not set. Please add your Groq API key first."
    )

client = Groq(api_key=api_key)

print("🤖 Groq Chatbot")
print("Type 'exit' to quit.\n")

messages = [
    {
        "role": "system",
        "content": "You are a strict assistant that provides concise and accurate answers to user queries."
    }
]

while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Thank You for using Me.Goodbye!")
        break

    if not user_input:
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.7,
            max_tokens=1024
        )

        answer = response.choices[0].message.content

        print(f"\nBot: {answer}\n")

        messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as error:
        print(f"\nError: {error}\n")