# app/main.py

import asyncio

from app.camera import fake_camera_loop
from app.sensors import fake_sensor_loop
from app.engine import engine_loop
from app.osc import osc_loop


async def main():
    await asyncio.gather(
        fake_camera_loop(),
        fake_sensor_loop(),
        engine_loop(),
        osc_loop(),
    )


if __name__ == "__main__":
    asyncio.run(main())