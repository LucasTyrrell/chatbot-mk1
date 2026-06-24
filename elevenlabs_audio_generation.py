from dotenv import load_dotenv
import requests
import pygame
import io
import os


load_dotenv()



def convert_text_to_speech(text, voice_id):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

    headers = {
        "xi-api-key": os.getenv("ELEVENLABS_API_KEY"),
        "Content-Type": "application/json"
    }

    data = {
        "text": text,
        "model_id": "eleven_multilingual_v2"
    }
    response = requests.post(url, headers=headers, json=data)

    pygame.mixer.init()
    pygame.mixer.music.load(io.BytesIO(response.content))
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
