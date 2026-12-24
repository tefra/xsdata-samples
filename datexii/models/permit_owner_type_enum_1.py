from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class PermitOwnerTypeEnum1(StrEnum):
    VEHICLE = "vehicle"
    VEHICLE_OCCUPANT = "vehicleOccupant"
    VEHICLE_OWNER = "vehicleOwner"
    EXTENDED = "_extended"
