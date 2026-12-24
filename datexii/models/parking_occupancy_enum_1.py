from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingOccupancyEnum1(StrEnum):
    EXPECT_CAR_PARK_TO_BE_FULL = "expectCarParkToBeFull"
    PERCENTAGE10 = "percentage10"
    PERCENTAGE20 = "percentage20"
    PERCENTAGE30 = "percentage30"
    PERCENTAGE40 = "percentage40"
    PERCENTAGE50 = "percentage50"
    PERCENTAGE60 = "percentage60"
    PERCENTAGE70 = "percentage70"
    PERCENTAGE80 = "percentage80"
    PERCENTAGE90 = "percentage90"
    FULL = "full"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
