from __future__ import annotations

from enum import StrEnum


class MeasureNumberingSystem(StrEnum):
    NONE = "none"
    ONLY_TOP = "only-top"
    ALSO_TOP = "also-top"
    ONLY_BOTTOM = "only-bottom"
    ALSO_BOTTOM = "also-bottom"
