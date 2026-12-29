from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StTextVerticalType(StrEnum):
    HORZ = "horz"
    VERT = "vert"
    VERT270 = "vert270"
    WORD_ART_VERT = "wordArtVert"
    EA_VERT = "eaVert"
    MONGOLIAN_VERT = "mongolianVert"
    WORD_ART_VERT_RTL = "wordArtVertRtl"
