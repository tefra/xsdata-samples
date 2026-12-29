from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


class StStrokeLineStyle(StrEnum):
    SINGLE = "single"
    THIN_THIN = "thinThin"
    THIN_THICK = "thinThick"
    THICK_THIN = "thickThin"
    THICK_BETWEEN_THIN = "thickBetweenThin"
