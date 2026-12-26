from __future__ import annotations

from enum import StrEnum


class DirectionSystem(StrEnum):
    NONE = "none"
    ONLY_TOP = "only-top"
    ALSO_TOP = "also-top"
