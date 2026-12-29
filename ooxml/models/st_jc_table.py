from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StJcTable(StrEnum):
    CENTER = "center"
    END = "end"
    LEFT = "left"
    RIGHT = "right"
    START = "start"
