from __future__ import annotations

from enum import StrEnum


class CancelLocation(StrEnum):
    LEFT = "left"
    RIGHT = "right"
    BEFORE_BARLINE = "before-barline"
