from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class EntrancePurposeEnumeration(StrEnum):
    """
    Allowed values for ENTRANCE purpose.

    Attributes:
        MAIN:
        SIDE:
        BACK:
        SECONDARY: Indirect access, e.g., via a shop or restaurant.
        WITHIN_STOP_PLACE: An ENTRANCE for which IsExternal is false.
        EMERGENCY_ONLY:
        OTHER:
    """

    MAIN = "main"
    SIDE = "side"
    BACK = "back"
    SECONDARY = "secondary"
    WITHIN_STOP_PLACE = "withinStopPlace"
    EMERGENCY_ONLY = "emergencyOnly"
    OTHER = "other"
