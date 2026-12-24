from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class EntrancePurposeEnumeration(StrEnum):
    MAIN = "main"
    SIDE = "side"
    BACK = "back"
    SECONDARY = "secondary"
    WITHIN_STOP_PLACE = "withinStopPlace"
    EMERGENCY_ONLY = "emergencyOnly"
    OTHER = "other"
