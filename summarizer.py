import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# 1️⃣ Read notes.txt
with open("notes.txt", "r") as file:
    content = file.read()

# 2️⃣ Send content to ChatGPT for summarization
response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "user", "content": f"Summarize this text:\n\n{content}"}
    ],
    temperature=0.5,
    max_tokens=100
)

summary = response.choices[0].message.content

# 3️⃣ Save summary to summary.txt
with open("summary.txt", "w") as file:
    file.write(summary)

print("Summary saved to summary.txt")
user= input("need to print??=").lower()
if user=="yes":
    with open("summary.txt", "r") as file:
        content=file.read()
        print(content)
else:
    print("Okay Done")