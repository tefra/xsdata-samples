from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class MetroSubmodeEnumeration(StrEnum):
    """
    Values for Metro MODEs of TRANSPORT: TPEG pti_table_04.

    Attributes:
        UNKNOWN:
        UNDEFINED:
        METRO:
        TUBE: DEPRECATED. Use metro
        URBAN_RAILWAY: Replaces the Mode urbanRail.
    """

    UNKNOWN = "unknown"
    UNDEFINED = "undefined"
    METRO = "metro"
    TUBE = "tube"
    URBAN_RAILWAY = "urbanRailway"
