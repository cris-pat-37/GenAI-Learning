import os
from dotenv import load_dotenv

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

load_dotenv()

def get_client(api_key=None, base_url=None):
    if OpenAI is None:
        raise RuntimeError("openai package is not installed.")
    api_key = api_key or os.getenv("GROQ_API_KEY")
    base_url = base_url or "https://api.groq.com/openai/v1"
    return OpenAI(
        api_key=api_key,
        base_url=base_url
    )


def get_chatbot_response(prompt, client=None, model="llama-3.1-8b-instant", temperature=0.7, max_tokens=250):
    if not prompt or not prompt.strip():
        return ""
    if client is None:
        client = get_client()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=temperature,
        max_tokens=max_tokens
    )

    if response and response.choices:
        return response.choices[0].message.content
    return ""

def main():
    client = get_client()
    print("Simple Groq Chatbot")
    print("Type 'exit' to quit\n")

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
            ai_response = get_chatbot_response(user_input, client=client)
            print("\nAI:", ai_response)
            print("\n")
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()

