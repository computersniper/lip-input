from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Frame:
    time_ms: int
    width: int
    height: int
    gray: bytes


@dataclass(frozen=True)
class Clip:
    session_id: str
    frames: tuple[Frame, ...]


@dataclass(frozen=True)
class Context:
    selection: str = ""
    dialogue: tuple[str, ...] = ()
    vocabulary: tuple[str, ...] = ()


@dataclass(frozen=True)
class Candidate:
    id: str
    text: str
    score: float


class Recognizer(Protocol):
    def decode(self, clip: Clip) -> tuple[Candidate, ...]: ...


class Ranker(Protocol):
    def order(self, items: tuple[Candidate, ...], context: Context) -> tuple[str, ...]: ...
