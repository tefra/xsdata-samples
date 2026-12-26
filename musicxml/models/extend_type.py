from __future__ import annotations

from enum import StrEnum


class ExtendType(StrEnum):
    START = "start"
    STOP = "stop"
    CONTINUE = "continue"
