from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class FlooringStatusEnumeration(StrEnum):
    GOOD = "good"
    WORN = "worn"
    DISCOMFORTABLE = "discomfortable"
    HAZARDOUS = "hazardous"
    UNKNOWN = "unknown"
