from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingSafetyEnum1(StrEnum):
    PEDESTRIAN_SAFETY = "pedestrianSafety"
    CLEAR_SAFETY_SIGNS = "clearSafetySigns"
    SAFE_DECELERATION_AND_ACCELERATION = "safeDecelerationAndAcceleration"
    CLEAR_DISTINCTION_CARS_HGV = "clearDistinctionCarsHGV"
    EMERGENCY_SAFETY = "emergencySafety"
    SEPERATED_DANGEROUS_GOOD = "seperatedDangerousGood"
    EXTENDED = "_extended"
