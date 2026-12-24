from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


class CapacityManagementMeasureEnum1(StrEnum):
    ACCESS_MEASURES = "accessMeasures"
    CAPACITY_INCREASE = "capacityIncrease"
    CAPACITY_REDUCTION = "capacityReduction"
    INFLOW_REDUCTION = "inflowReduction"
    OUTFLOW_INCREASE = "outflowIncrease"
    PARKING_MEASURES = "parkingMeasures"
    SIGNAL_MEASURES = "signalMeasures"
    OTHER = "other"
    EXTENDED = "_extended"
