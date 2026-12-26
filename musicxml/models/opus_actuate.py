from __future__ import annotations

from enum import StrEnum


class OpusActuate(StrEnum):
    ON_REQUEST = "onRequest"
    ON_LOAD = "onLoad"
    OTHER = "other"
    NONE = "none"
