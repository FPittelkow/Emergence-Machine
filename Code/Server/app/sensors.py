# app/sensors.py

import asyncio
import random
from app.state import state


async def fake_sensor_loop():
    while True:
        async with state.lock:
            state.raw.temperature = 20.0 + random.random() * 5.0

        await asyncio.sleep(1.0)