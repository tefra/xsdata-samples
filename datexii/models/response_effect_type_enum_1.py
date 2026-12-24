from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


class ResponseEffectTypeEnum1(StrEnum):
    CAPACITY_INCREASE = "capacityIncrease"
    INFLOW_REDUCTION = "inflowReduction"
    OUTFLOW_INCREASE = "outflowIncrease"
    PREWARNING = "prewarning"
    REROUTING = "rerouting"
    EXTENDED = "_extended"
