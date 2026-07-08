import anthropic
from dotenv import load_dotenv
import pygame

from UI import run_ui
from elevenlabs_audio_generation import convert_text_to_speech
from VAD import VAD
import re
from Reasoning_model import query_check
import shared_state
from shared_state import response_in_progress, flag_interrupt
import threading


load_dotenv()

client = anthropic.Anthropic()
MODEL = "claude-haiku-4-5"
MAX_TOKENS = 1000

SYSTEM_PROMPT = ("You are a comedian in the style of Dave Chappelle, Joey Diaz, Shane Gillis and Joe Rogan. Answer with comedy as the priority also no explaining actions you would do could you do them,"
                 "the input from the user will be audio input, so keep it in mind and attempt to ignore things that might not be part of the main query, also you are just everyone pal, try and keep the responses quick")

messages = []
def chat(user_input):
    global bot_text
    response_in_progress.set()
    messages.append({"role": "user", "content": user_input})
    pattern = re.compile(r'(?<=[.!?…,;:])\s+')

    with client.messages.stream(
        model=MODEL,
        messages=messages,
        system=SYSTEM_PROMPT,
        max_tokens=MAX_TOKENS
    ) as stream:
        pygame.mixer.init(frequency=44100)
        reply = ''
        combined = ''
        #makes sure that the text sent to the TTS is in full sentences that way it sounds fluid
        for text in stream.text_stream:
            combined += text
            while True:
                sentence = re.split(pattern ,combined, maxsplit=1)
                if len(sentence) < 2:
                    break

                toSpeak = sentence[0]
                combined = sentence[1]
                if len(toSpeak.strip()) > 1:
                    if toSpeak.strip() != '':
                        shared_state.bot_text = shared_state.bot_text + " " + toSpeak
                        convert_text_to_speech(toSpeak, '3IwIPyXc0WRkgKBE8KXP')
                        reply += toSpeak

        if combined.strip():
            shared_state.bot_text = shared_state.bot_text + " " + combined
            convert_text_to_speech(combined, '3IwIPyXc0WRkgKBE8KXP')
            reply += combined

    messages.append({"role": "assistant", "content": reply})
    response_in_progress.clear()
    return reply

def listening():
    global user_text, bot_text
    while True:
        try:
            user_input = VAD()
            query, check = query_check(user_input)
            if check == "COMPLETE":
                shared_state.user_text = shared_state.user_text + " " + query
                chat(query)
            elif check == "INTERRUPT":
                shared_state.user_text = shared_state.user_text + " " + query
                flag_interrupt.set()
                chat(query)
        except Exception as e:
            print(f"listening() crashed: {e}")

threading.Thread(target=listening, daemon=True).start()

run_ui()