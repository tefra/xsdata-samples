from __future__ import annotations

from enum import StrEnum


class BracketType(StrEnum):
    START = "start"
    STOP = "stop"
    CONTINUE = "continue"
