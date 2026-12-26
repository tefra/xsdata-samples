from __future__ import annotations

from enum import StrEnum


class OctaveShiftType(StrEnum):
    UP = "up"
    DOWN = "down"
    STOP = "stop"
    CONTINUE = "continue"
