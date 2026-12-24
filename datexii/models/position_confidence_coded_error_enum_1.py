from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class PositionConfidenceCodedErrorEnum1(StrEnum):
    OUT_OF_RANGE = "outOfRange"
    UNAVAILABLE = "unavailable"
    EXTENDED = "_extended"
