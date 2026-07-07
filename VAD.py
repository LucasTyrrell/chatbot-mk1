import numpy as np
import pyaudio
from silero_vad import load_silero_vad, VADIterator
from elevenlabs_audio_generation import *

FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000
FRAMES_PER_BUFFER = 512

audio = pyaudio.PyAudio()

stream = audio.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=FRAMES_PER_BUFFER)

def get_next_audio_frame(stream):
    data = stream.read(FRAMES_PER_BUFFER, exception_on_overflow=False)
    audio_data = np.frombuffer(data, dtype=np.int16)
    return audio_data.astype(np.float32) / 32768.0 #puts it in the format silero expects


#VAD model setup

model = load_silero_vad()
vad_iteratior = VADIterator(
    model,
    sampling_rate=RATE,
    threshold=0.5,
    min_silence_duration_ms=700,
    speech_pad_ms=200
)


is_speaking = False
audio_buffer = []

def VAD():
    global is_speaking, audio_buffer, RATE

    while True:
        chunk = get_next_audio_frame(stream)

        if is_speaking == True:
                audio_buffer.append(chunk)

        result = vad_iteratior(chunk, return_seconds=False)

        if result is not None:
            if "start" in result:
                is_speaking = True
                audio_buffer = [chunk]
                print("user started talking")
            elif "end" in result:
                is_speaking = False
                full_speach = np.concatenate(audio_buffer) if audio_buffer else np.array([])
                audio_buffer = []
                text = convert_speech_to_text(full_speach, RATE)

                return text

#threading.Thread(target=VAD, daemon=True).start()