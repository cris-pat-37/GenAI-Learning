import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def get_client():
    return OpenAI(
        api_key=os.getenv("GROQ_API_KEY"),
        base_url="https://api.groq.com/openai/v1"
    )

def get_response(user_input, client=None, model="llama-3.1-8b-instant", temperature=0.7, max_tokens=250):
    if client is None:
        client = get_client()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": user_input}
        ],
        temperature=temperature,
        max_tokens=max_tokens
    )

    return response.choices[0].message.content

def main():
    print("Simple Groq Chatbot")
    print("Type 'exit' to quit\n")

    client = get_client()

    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if user_input.strip().lower() == "exit":
            print("Goodbye.")
            break

        if not user_input.strip():
            continue

        try:
            bot_response = get_response(user_input, client=client)
            print("\nAI:", bot_response)
            print("\n")

        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()

