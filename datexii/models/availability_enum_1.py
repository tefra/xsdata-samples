from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


class AvailabilityEnum1(StrEnum):
    AVAILABLE = "available"
    NOT_AVAILABLE = "notAvailable"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
