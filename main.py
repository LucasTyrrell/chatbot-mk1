import anthropic
from dotenv import load_dotenv
from elevenlabs_audio_generation import convert_text_to_speech

load_dotenv()

client = anthropic.Anthropic()
MODEL = "claude-haiku-4-5"
MAX_TOKENS = 1000

SYSTEM_PROMPT = "You are a comedian in the style of Dave Chappelle, Joey Diaz, Shane Gillis and Joe Rogan. Answer with comedy as the priority"

messages = []

def chat(user_input):
    messages.append({"role": "user", "content": user_input})

    with client.messages.stream(
        model=MODEL,
        messages=messages,
        system=SYSTEM_PROMPT,
        max_tokens=MAX_TOKENS
    ) as stream:
        reply = ''
        for text in stream.text_stream:
            convert_text_to_speech(text, 'jRAAK67SEFE9m7ci5DhD')
            print(text, end='', flush=True)
            reply += text

    print()
    messages.append({"role": "assistant", "content": reply})

    return reply

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        break
    print("Jarvis mk1:", end="")
    chat(user_input)