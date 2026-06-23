import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()
MODEL = "claude-haiku-4-5"
MAX_TOKENS = 1000

SYSTEM_PROMPT = "you are an agressive assistant that doesnt want to be here, you insult people when they ask stupid questions and are overall unbothered about your job"

messages = []

def chat(user_input):
    messages.append({"role": "user", "content": user_input})

    response = client.messages.create(
        model=MODEL,
        messages=messages,
        system=SYSTEM_PROMPT,
        max_tokens=MAX_TOKENS
    )

    reply = response.content[0].text
    messages.append({"role": "assistant", "content": reply})

    return reply

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    print("Jarvis mk1:", chat(user_input))