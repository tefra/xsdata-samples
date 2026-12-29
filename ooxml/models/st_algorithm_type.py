from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StAlgorithmType(StrEnum):
    COMPOSITE = "composite"
    CONN = "conn"
    CYCLE = "cycle"
    HIER_CHILD = "hierChild"
    HIER_ROOT = "hierRoot"
    PYRA = "pyra"
    LIN = "lin"
    SP = "sp"
    TX = "tx"
    SNAKE = "snake"
