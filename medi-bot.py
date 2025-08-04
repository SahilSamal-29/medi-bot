import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(dotenv_path="c:/Users/samal/Python/medi-bot/.env")
print("DEBUG: GROQ_API_KEY from env:", os.environ.get("GROQ_API_KEY"))

api_key = os.getenv('GROQ_API_KEY')
if not api_key:
    print("Error: GROQ_API_KEY not set in environment.")
    exit(1)

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

while True:
    user_input = input("you: ")
    if user_input.lower() == "quit":
        print("bot: Goodbye!")
        break
    try:
        response = client.chat.completions.create(
            model="llama3-70b-8192",
            messages=[
                {"role": "user", "content": user_input}
            ]
        )
        print("bot:", response.choices[0].message.content)
    except Exception as e:
        print("bot: Sorry, there was an error:", e)