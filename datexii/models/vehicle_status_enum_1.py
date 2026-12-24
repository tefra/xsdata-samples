from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class VehicleStatusEnum1(StrEnum):
    ABANDONED = "abandoned"
    BROKEN_DOWN = "brokenDown"
    BURNT_OUT = "burntOut"
    DAMAGED = "damaged"
    DAMAGED_AND_IMMOBILIZED = "damagedAndImmobilized"
    IN_DITCH = "inDitch"
    JACKNIFED = "jacknifed"
    OFF_ROAD = "offRoad"
    ON_FIRE = "onFire"
    ON_TOP_OF_CRASH_BARRIER = "onTopOfCrashBarrier"
    ON_WHEELS = "onWheels"
    OVERTURNED = "overturned"
    ROLLABLE = "rollable"
    SPUN_AROUND = "spunAround"
    EXTENDED = "_extended"
