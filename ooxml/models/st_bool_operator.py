from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StBoolOperator(StrEnum):
    NONE = "none"
    EQU = "equ"
    GTE = "gte"
    LTE = "lte"
