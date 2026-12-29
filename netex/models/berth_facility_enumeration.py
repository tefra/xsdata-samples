from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BerthFacilityEnumeration(StrEnum):
    """
    Allowed values for Berth Facility:
    """

    LOWER = "lower"
    MIDDLE = "middle"
    UPPER = "upper"
    BOTH = "both"
    ALL = "all"
