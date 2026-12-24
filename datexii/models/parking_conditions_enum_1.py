from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingConditionsEnum1(StrEnum):
    NORMAL_PARKING_CONDITIONS_SUSPENDED = "normalParkingConditionsSuspended"
    SPECIAL_PARKING_CONDITIONS_IN_FORCE = "specialParkingConditionsInForce"
    OTHER = "other"
    EXTENDED = "_extended"
