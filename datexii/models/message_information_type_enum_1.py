from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class MessageInformationTypeEnum1(StrEnum):
    CAMPAIGN_MESSAGE = "campaignMessage"
    DATE_TIME = "dateTime"
    FUTURE_INFORMATION = "futureInformation"
    INSTRUCTION_OR_MESSAGE = "instructionOrMessage"
    SITUATION_WARNING = "situationWarning"
    TEMPERATURE = "temperature"
    TRAFFIC_MANAGEMENT = "trafficManagement"
    TRAVEL_TIME = "travelTime"
    EXTENDED = "_extended"
