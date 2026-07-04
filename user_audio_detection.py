
import requests
import os


def convert_speech_to_text(audio):
    url = f"https://api.elevenlabs.io/v1/speech-to-text"

    headers = {
        "xi-api-key": os.getenv("ELEVENLABS_API_KEY"),
        "Content-Type": "application/json"
    }

    data = {
        "text": audio,
        "model_id": "eleven_monolingual_v1"
    }

    response = requests.post(url, headers=headers, json=data)

    return response