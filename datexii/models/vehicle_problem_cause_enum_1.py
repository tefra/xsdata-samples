from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class VehicleProblemCauseEnum1(StrEnum):
    AIR_SYSTEM = "airSystem"
    BATTERY = "battery"
    BRAKING_SYSTEM = "brakingSystem"
    COOLING_SYSTEM = "coolingSystem"
    DECOUPLED_TRAILER = "decoupledTrailer"
    DIVER_PROBLEM = "diverProblem"
    ELECTRICAL_SYSTEM = "electricalSystem"
    FLAT_TYRE = "flatTyre"
    FUEL_SYSTEM = "fuelSystem"
    GEAR = "gear"
    LOAD_PROBLEM = "loadProblem"
    LOST_WHEEL = "lostWheel"
    MOTOR_MECHANICS = "motorMechanics"
    OIL_LEAKAGE = "oilLeakage"
    SUSPENSION = "suspension"
    OTHER = "other"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
