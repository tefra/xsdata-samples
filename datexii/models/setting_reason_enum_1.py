from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class SettingReasonEnum1(StrEnum):
    SITUATION = "situation"
    OPERATOR_CREATED = "operatorCreated"
    TRAFFIC_MANAGEMENT = "trafficManagement"
    TRAVEL_TIME = "travelTime"
    CAMPAIGN = "campaign"
    DEFAULT = "default"
    EXTENDED = "_extended"
