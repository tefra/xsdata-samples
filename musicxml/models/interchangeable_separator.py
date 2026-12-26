from __future__ import annotations

from enum import StrEnum


class InterchangeableSeparator(StrEnum):
    NONE = "none"
    HORIZONTAL = "horizontal"
    DIAGONAL = "diagonal"
    VERTICAL = "vertical"
    ADJACENT = "adjacent"
