from __future__ import annotations

from enum import StrEnum


class TremoloType(StrEnum):
    START = "start"
    STOP = "stop"
    SINGLE = "single"
    UNMEASURED = "unmeasured"
