from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class OpenlrOrientationEnum1(StrEnum):
    NO_ORIENTATION_OR_UNKNOWN = "noOrientationOrUnknown"
    WITH_LINE_DIRECTION = "withLineDirection"
    AGAINST_LINE_DIRECTION = "againstLineDirection"
    BOTH = "both"
    EXTENDED = "_extended"
