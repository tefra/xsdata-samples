from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


class ConditionTypeEnum1(StrEnum):
    ACCESS_CONDITION = "accessCondition"
    DRIVER_CONDITION = "driverCondition"
    LOCATION_CONDITION = "locationCondition"
    NON_VEHICULAR_ROAD_USER_CONDITION = "nonVehicularRoadUserCondition"
    OCCUPANT_CONDITIONS = "occupantConditions"
    OTHER = "other"
    PERMIT_CONDITION = "permitCondition"
    REGISTRATION_CONDITION = "registrationCondition"
    RETROFITTING_CONDITION = "retrofittingCondition"
    ROAD_CONDITION = "roadCondition"
    STICKER_CONDITION = "stickerCondition"
    VALIDITY_CONDITION = "validityCondition"
    VEHICLE_CONDITION = "vehicleCondition"
    EXTENDED = "_extended"
