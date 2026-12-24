from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class AccessLaneTypeEnum1(StrEnum):
    ENTRY_ONLY = "entryOnly"
    EXIT_ONLY = "exitOnly"
    REVERSIBLE_LANE = "reversibleLane"
    SERVICE_VEHICLE_LANE = "serviceVehicleLane"
    EXTENDED = "_extended"
