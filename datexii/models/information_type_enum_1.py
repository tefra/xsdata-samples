from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class InformationTypeEnum1(StrEnum):
    SITUATION_INFORMATION = "situationInformation"
    WARNING = "warning"
    PROHIBITION = "prohibition"
    OBLIGATION = "obligation"
    DESTINATION = "destination"
    TRAVEL_TIME = "travelTime"
    DELAY = "delay"
    LOCATION = "location"
    VEHICLE_TYPE = "vehicleType"
    GENERAL_INFORMATION = "generalInformation"
    BLANK = "blank"
    OTHER = "other"
    EXTENDED = "_extended"
