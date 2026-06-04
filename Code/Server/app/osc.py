# from pythonosc.udp_client import SimpleUDPClient
# import time
# import random

# client = SimpleUDPClient("192.168.178.78", 8000)

# while True:
#     client.send_message("/dial", random.uniform(0, 1))
#     time.sleep(1)

# app/osc.py

import asyncio
from pythonosc.udp_client import SimpleUDPClient
from app.state import state


client = SimpleUDPClient("192.168.178.78", 8000)


async def osc_loop():
    while True:
        async with state.lock:
            engine = state.engine
            raw = state.raw

            messages = {
                "/emergence/raw/motion": raw.motion,
                "/emergence/raw/brightness": raw.brightness,
                "/emergence/raw/audio_energy": raw.audio_energy,
                "/emergence/engine/complexity": engine.complexity,
                "/emergence/engine/tension": engine.tension,
                "/emergence/engine/coherence": engine.coherence,
            }

        for address, value in messages.items():
            client.send_message(address, value)

        await asyncio.sleep(0.5)