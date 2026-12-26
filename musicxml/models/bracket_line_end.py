from __future__ import annotations

from enum import StrEnum


class BracketLineEnd(StrEnum):
    UP = "up"
    DOWN = "down"
    BOTH = "both"
    ARROW = "arrow"
    NONE = "none"
