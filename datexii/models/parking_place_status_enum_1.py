from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingPlaceStatusEnum1(StrEnum):
    FULL = "full"
    FULL_AT_ENTRANCE = "fullAtEntrance"
    SPACES_AVAILABLE = "spacesAvailable"
    ALMOST_FULL = "almostFull"
    OVERCROWDING = "overcrowding"
    OVERCROWDING_LEVEL1 = "overcrowdingLevel1"
    OVERCROWDING_LEVEL2 = "overcrowdingLevel2"
    NO_OVERCROWDING = "noOvercrowding"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
