import threading
import queue
import collections

#threading events
bot_is_speaking = threading.Event()
voice_detected = threading.Event()
response_in_progress = threading.Event()


audio_queue = queue.Queue()
audio_buffer = []
waveform_display_buffer = collections.deque(maxlen=300)

user_text = ""
bot_text = ""