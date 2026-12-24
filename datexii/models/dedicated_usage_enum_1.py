from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class DedicatedUsageEnum1(StrEnum):
    ENERGY_INFORMATION = "energyInformation"
    INSPECTION_AREA = "inspectionArea"
    LANE_CONTROL_SYSTEM = "laneControlSystem"
    PARKING_INFORMATION = "parkingInformation"
    RAMP_METERING = "rampMetering"
    TUNNEL_MANAGEMENT = "tunnelManagement"
    OTHER = "other"
    EXTENDED = "_extended"
