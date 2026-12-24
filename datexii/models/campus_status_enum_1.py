from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class CampusStatusEnum1(StrEnum):
    ALL_PARKINGS_FULL = "allParkingsFull"
    MULTI_STOREY_PARKINGS_FULL = "multiStoreyParkingsFull"
    NO_MORE_PARKING_SPACES_AVAILABLE = "noMoreParkingSpacesAvailable"
    ENOUGH_SPACES_AVAILABLE = "enoughSpacesAvailable"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
