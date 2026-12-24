from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


class EuSpecialPurposeVehicleEnum1(StrEnum):
    MOTOR_CARAVAN = "motorCaravan"
    ARMOURED_VEHICLE = "armouredVehicle"
    AMBULANCE = "ambulance"
    HEARSE = "hearse"
    TRAILER_CARAVAN = "trailerCaravan"
    MOBILE_CRANE = "mobileCrane"
    OTHER_SPECIAL_PURPOSE_VEHICLE = "otherSpecialPurposeVehicle"
    WHEEL_CHAIR_ACCESSIBLE_VEHICLE = "wheelChairAccessibleVehicle"
    EXTENDED = "_extended"
