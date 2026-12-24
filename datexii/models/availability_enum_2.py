from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class AvailabilityEnum2(StrEnum):
    AVAILABLE = "available"
    NOT_AVAILABLE = "notAvailable"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
