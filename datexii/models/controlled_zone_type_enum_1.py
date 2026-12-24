from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


class ControlledZoneTypeEnum1(StrEnum):
    LIMITED_TRAFFIC_ZONE = "limitedTrafficZone"
    LOW_EMISSION_ZONE = "lowEmissionZone"
    PEDESTRIAN_ZONE = "pedestrianZone"
    RESTRICTED_PARKING_ZONE = "restrictedParkingZone"
    ZERO_EMISSION_ZONE = "zeroEmissionZone"
    EXTENDED = "_extended"
