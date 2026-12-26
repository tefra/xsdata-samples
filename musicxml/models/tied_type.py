from __future__ import annotations

from enum import StrEnum


class TiedType(StrEnum):
    START = "start"
    STOP = "stop"
    CONTINUE = "continue"
    LET_RING = "let-ring"
