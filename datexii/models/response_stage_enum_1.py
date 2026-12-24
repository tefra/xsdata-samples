from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


class ResponseStageEnum1(StrEnum):
    PREWARNING = "prewarning"
    BASIC = "basic"
    TRAFFIC_CONDITION = "trafficCondition"
    EXTENDED = "_extended"
