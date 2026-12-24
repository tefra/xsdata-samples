from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingRouteOrientationEnum1(StrEnum):
    TOWARDS_PARKING_SITE = "towardsParkingSite"
    AWAY_FROM_PARKING_SITE = "awayFromParkingSite"
    EXTENDED = "_extended"
