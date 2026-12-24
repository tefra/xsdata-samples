from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


class ReroutingTypeEnum1(StrEnum):
    ALTERNATIVE = "alternative"
    KPI_FOR_NAVIGATION_SERVICES = "kpiForNavigationServices"
    PARK_AND_RIDE = "parkAndRide"
    PARKING_GUIDANCE = "parkingGuidance"
    STRATEGY_CONFORM = "strategyConform"
    URBAN_COMPATIBLE = "urbanCompatible"
    EXTENDED = "_extended"
