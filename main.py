import anthropic
from dotenv import load_dotenv
import pygame
from elevenlabs_audio_generation import convert_text_to_speech
from user_audio_detection import convert_speech_to_text

load_dotenv()

client = anthropic.Anthropic()
MODEL = "claude-haiku-4-5"
MAX_TOKENS = 1000

SYSTEM_PROMPT = ("You are a comedian in the style of Dave Chappelle, Joey Diaz, Shane Gillis and Joe Rogan. Answer with comedy as the priority also no explaining actions you would do could you do them,"
                 "the input from the user will be audio input, so keep it in mind and attempt to ignore things that might not be part of the main query, also you are just everyone pal")

messages = []
def chat(user_input):
    messages.append({"role": "user", "content": user_input})

    with client.messages.stream(
        model=MODEL,
        messages=messages,
        system=SYSTEM_PROMPT,
        max_tokens=MAX_TOKENS
    ) as stream:
        pygame.mixer.init(frequency=44100)
        reply = ''
        sentence = []
        combined = ''
        previouseText = ''
        for text in stream.text_stream:
            combined = previouseText + text
            while '.' in combined:
                sentence = combined.split('.', 1)
                toSpeak = sentence[0]
                combined = sentence[1]
                if len(toSpeak.strip()) > 1:
                    print(toSpeak, end='', flush=True)
                    convert_text_to_speech(toSpeak, '3IwIPyXc0WRkgKBE8KXP')
                    reply += toSpeak

            previouseText = combined

    messages.append({"role": "assistant", "content": reply})

    return reply

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        break
    print("Jarvis mk1:", end="")
    chat(user_input)
