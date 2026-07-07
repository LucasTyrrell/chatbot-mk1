import anthropic
from anyio import current_effective_deadline
from dotenv import load_dotenv
import pygame
from elevenlabs_audio_generation import convert_text_to_speech
from VAD import VAD
import re

client = anthropic.Anthropic()
currentQuery = ""

def is_query_complete(user_input):
    QUERY_COMPLETE = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=5,
        system="You determine whether a spoken transcript represents a complete "
    "thought/sentence, or an incomplete fragment that was cut off. "
    "Respond with exactly one word: COMPLETE or INCOMPLETE. "
    "No punctuation, no explanation, nothing else.",
        messages=[{"role": "user", "content": user_input}],
    )
    answer = QUERY_COMPLETE.content[0].text.strip().upper()

    return answer

def query_check(user_input):
    global currentQuery
    print("current query: ", currentQuery)
    if currentQuery != "":
        currentQuery = currentQuery + "" + user_input
    else:
        currentQuery = user_input

    is_complete = is_query_complete(currentQuery)

    if is_complete == "COMPLETE":
        completeQuery = currentQuery
        currentQuery = ""
        return completeQuery

    elif is_complete == "INCOMPLETE":

        return False

