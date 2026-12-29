from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StCompoundLine(StrEnum):
    SNG = "sng"
    DBL = "dbl"
    THICK_THIN = "thickThin"
    THIN_THICK = "thinThick"
    TRI = "tri"
