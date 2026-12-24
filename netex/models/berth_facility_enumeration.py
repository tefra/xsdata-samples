from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BerthFacilityEnumeration(StrEnum):
    LOWER = "lower"
    MIDDLE = "middle"
    UPPER = "upper"
    BOTH = "both"
    ALL = "all"
