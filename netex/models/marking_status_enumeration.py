from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class MarkingStatusEnumeration(StrEnum):
    """
    Allowed values for the status of the ground marking.
    """

    NONE = "none"
    GOOD = "good"
    WORN = "worn"
    HAZARDOUS = "hazardous"
    UNKNOWN = "unknown"
