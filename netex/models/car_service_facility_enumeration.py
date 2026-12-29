from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class CarServiceFacilityEnumeration(StrEnum):
    """
    Allowed values for Car Service Facility.

    Attributes:
        UNKNOWN:
        VALET_PARKING: +v1.2.2
        CAR_WASH:
        VALET_CAR_WASH: +v1.2.2
        CAR_VALET_CLEAN:
        OIL_CHANGE:
        ENGINE_WARMING:
        PETROL:
        BATTERY_CARE: +v1.2.2
        RECHARGING: +v1.2.2
        TYRE_CHECK: +v1.2.2
        OTHER: +v1.2.2
    """

    UNKNOWN = "unknown"
    VALET_PARKING = "valetParking"
    CAR_WASH = "carWash"
    VALET_CAR_WASH = "valetCarWash"
    CAR_VALET_CLEAN = "carValetClean"
    OIL_CHANGE = "oilChange"
    ENGINE_WARMING = "engineWarming"
    PETROL = "petrol"
    BATTERY_CARE = "batteryCare"
    RECHARGING = "recharging"
    TYRE_CHECK = "tyreCheck"
    OTHER = "other"
