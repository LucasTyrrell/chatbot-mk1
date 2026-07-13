# JARVIS MK-1

A real time, voice driven conversational assistant built in Python. The idea is that you can speak to it naturally, it listens to the user with active voice detection making sure the user is finished
before sending the query to the LLM, a response is then returned using a TTS API with a live user interface that visualises it as it runs.

This is a prototype, a self-contained software proof of concept that will later be adapted as an in home assistant that can control a living room speaker setup.

## DEMO

[chatbot-mk1 – main.py 2026-07-13 15-07-46.mp4](../../Videos/Captures/chatbot-mk1%20%E2%80%93%20main.py%202026-07-13%2015-07-46.mp4)

## FEATURES

- Silero VAD uses real time voice detection listening continuously through the microphone detecting when the user starts and stops speaking

- Transcribes the users audio using elevenlabs speech to text api

- Uses a second reasoning model to determine if the user has completed the spoken query or has just delayed long enough for the VAD to stop detecting voice, in this event if the model decides the users query is incomplete it stores it, doesnt send it as a query and waits for further information.

- Streams a conversational response from the anthropic LLM, the text is then split into conversationally correct text chunks which are then spoken to the user using elevenlabs TTS api.

- the dialog between the bot and user is presented via a UI alongside the VAD waveform.

### SETUP
 
This requires that you have an anthropic and elevenlabs account with a sufficient amount of tokens, in order to run you must create API keys on both sites
```bash
git clone <repo-url>
cd chatbot-mk1
pip install -r requirements.txt
```
 
Create a `.env` file in the project root with your API credentials:
 
```
ANTHROPIC_API_KEY=your_key_here
ELEVENLABS_API_KEY=your_key_here
```
 
Run:
 
```bash
python main.py
```

### FUTURE ADDITIONS

This aims to be an in home assistant that can answer general questions and operate a sound system using spotify, this will use a raspberry pi to run the LLM and dispay the current song and an audio visualiser.

Features to add:

- An AI agent that has purpose built tools for queueing, pausing skipping and recommending spotify tracks

- A more complex model that has active memory and can store previous conversations 

- A more visually appealing user interface with an equaliser and audio visualiser along with displaying the current track

- implementation of echo cancelation, as this will be ran through speakers and not a headset therefore this will be required to prevent feedback loops
