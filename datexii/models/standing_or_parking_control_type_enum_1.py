from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class StandingOrParkingControlTypeEnum1(StrEnum):
    PARKING_PROHIBITED = "parkingProhibited"
    STANDING_AND_PARKING_PROHIBITED = "standingAndParkingProhibited"
    PARKING_PERMITTED = "parkingPermitted"
    PARKING_OUTSIDE_DESIGNATED_PARKING_SPACES_PROHIBITED = (
        "parkingOutsideDesignatedParkingSpacesProhibited"
    )
    EXTENDED = "_extended"
