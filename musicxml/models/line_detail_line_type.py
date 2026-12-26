from __future__ import annotations

from enum import StrEnum


class LineDetailLineType(StrEnum):
    SOLID = "solid"
    DASHED = "dashed"
    DOTTED = "dotted"
    WAVY = "wavy"
