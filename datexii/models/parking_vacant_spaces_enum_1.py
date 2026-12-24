from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingVacantSpacesEnum1(StrEnum):
    NO_PARKING_SPACES_AVAILABLE = "noParkingSpacesAvailable"
    EXPECT_NO_SPACES_AVAILABLE = "expectNoSpacesAvailable"
    ONLY_AFEW_SPACES_AVAILABLE = "onlyAFewSpacesAvailable"
    LESS_THAN10_SPACES_AVAILABLE = "lessThan10SpacesAvailable"
    LESS_THAN20_SPACES_AVAILABLE = "lessThan20SpacesAvailable"
    LESS_THAN30_SPACES_AVAILABLE = "lessThan30SpacesAvailable"
    LESS_THAN40_SPACES_AVAILABLE = "lessThan40SpacesAvailable"
    LESS_THAN50_SPACES_AVAILABLE = "lessThan50SpacesAvailable"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
