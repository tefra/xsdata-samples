from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StBreakpoint(StrEnum):
    END_CNV = "endCnv"
    BAL = "bal"
    FIXED = "fixed"
