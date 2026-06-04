# app/engine.py

import asyncio
from app.state import state


def clamp(x: float) -> float:
    return max(0.0, min(1.0, x))


async def engine_loop():
    while True:
        async with state.lock:
            r = state.raw

            state.engine.complexity = clamp(
                0.6 * r.motion + 0.4 * r.audio_energy
            )

            state.engine.tension = clamp(
                abs(r.motion - r.brightness)
            )

            state.engine.coherence = clamp(
                1.0 - state.engine.tension
            )

        await asyncio.sleep(0.05)