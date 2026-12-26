from __future__ import annotations

from enum import StrEnum


class SlurType(StrEnum):
    START = "start"
    STOP = "stop"
    CONTINUE = "continue"
