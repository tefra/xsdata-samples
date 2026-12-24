from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingModeEnum1(StrEnum):
    PERPENDICULAR_PARKING = "perpendicularParking"
    PARALLEL_PARKING = "parallelParking"
    ECHELON_PARKING = "echelonParking"
    PARKING_ON_OPPOSITE_SIDE_OF_ROAD = "parkingOnOppositeSideOfRoad"
    OTHER = "other"
    EXTENDED = "_extended"
