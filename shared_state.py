import threading
import queue

#threading events
bot_is_speaking = threading.Event()
flag_interrupt = threading.Event()
response_in_progress = threading.Event()


audio_queue = queue.Queue()

user_text = ""
bot_text = ""