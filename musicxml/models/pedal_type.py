from __future__ import annotations

from enum import StrEnum


class PedalType(StrEnum):
    START = "start"
    STOP = "stop"
    SOSTENUTO = "sostenuto"
    CHANGE = "change"
    CONTINUE = "continue"
    DISCONTINUE = "discontinue"
    RESUME = "resume"
