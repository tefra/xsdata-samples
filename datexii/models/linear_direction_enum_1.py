from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class LinearDirectionEnum1(StrEnum):
    BOTH = "both"
    OPPOSITE = "opposite"
    ALIGNED = "aligned"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
