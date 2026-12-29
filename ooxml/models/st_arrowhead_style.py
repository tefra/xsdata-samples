from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StArrowheadStyle(StrEnum):
    AUTO = "auto"
    ARR = "arr"
    NO_ARR = "noArr"
