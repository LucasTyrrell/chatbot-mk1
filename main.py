import anthropic
from dotenv import load_dotenv
import pygame

from UI import run_ui
from elevenlabs_audio_generation import convert_text_to_speech
from VAD import VAD
import re
from Reasoning_model import query_check
import shared_state
from shared_state import response_in_progress
import threading


load_dotenv()

client = anthropic.Anthropic()
MODEL = "claude-haiku-4-5"
MAX_TOKENS = 1000

SYSTEM_PROMPT = ("You are Jarvis, a witty and personable voice assistant. Keep responses "
    "conversational, concise, and natural-sounding, as if speaking aloud — "
    "avoid long lists or anything that reads better than it sounds. "
    "You can be dry, clever, and a little playful, but stay tasteful and "
    "helpful rather than crude. Don't narrate actions or stage directions "
    "(no asterisks, no 'chuckles' or similar) since your responses are "
    "converted directly to speech. The input you receive comes from voice "
    "transcription, so it may contain minor errors or filler — infer the "
    "intended meaning rather than commenting on transcription issues.")

messages = []
def chat(user_input):
    global bot_text
    response_in_progress.set()
    shared_state.bot_text = ""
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
                shared_state.user_text = query
                chat(query)
        except Exception as e:
            print(f"listening() crashed: {e}")

threading.Thread(target=listening, daemon=True).start()

run_ui()