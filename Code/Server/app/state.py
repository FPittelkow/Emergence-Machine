# # app/state.py

# from dataclasses import dataclass

# @dataclass
# class EmergenceState:
#     motion: float = 0.0
#     brightness: float = 0.0
#     audio_energy: float = 0.0
#     temperature: float = 0.0

# app/state.py

from dataclasses import dataclass, asdict
import asyncio


@dataclass
class RawState:
    motion: float = 0.0
    brightness: float = 0.0
    audio_energy: float = 0.0
    temperature: float = 0.0


@dataclass
class EngineState:
    complexity: float = 0.0
    tension: float = 0.0
    coherence: float = 0.0


@dataclass
class AppState:
    raw: RawState
    engine: EngineState
    lock: asyncio.Lock

    def snapshot(self) -> dict:
        return {
            "raw": asdict(self.raw),
            "engine": asdict(self.engine),
        }


state = AppState(
    raw=RawState(),
    engine=EngineState(),
    lock=asyncio.Lock(),
)