# app/camera.py

import asyncio
import random
from app.state import state


async def fake_camera_loop():
    while True:
        async with state.lock:
            state.raw.motion = random.random()
            state.raw.brightness = random.random()

        await asyncio.sleep(0.05)