from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class ConstructionWorkTypeEnum1(StrEnum):
    BLASTING_WORK = "blastingWork"
    CONSTRUCTION_WORK = "constructionWork"
    DEMOLITION_WORK = "demolitionWork"
    ROAD_IMPROVEMENT_OR_UPGRADING = "roadImprovementOrUpgrading"
    ROAD_WIDENING_WORK = "roadWideningWork"
    EXTENDED = "_extended"
