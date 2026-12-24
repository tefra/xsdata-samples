from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ElementDescriptorEnum1(StrEnum):
    FLOOR_OR_LEVEL = "floorOrLevel"
    ROW = "row"
    STREET = "street"
    BUILDING = "building"
    STATISTICS_ONLY = "statisticsOnly"
    MIXED_USAGE = "mixedUsage"
    SINGLE_PARAMETERS = "singleParameters"
    LOGICAL_STRUCTURE = "logicalStructure"
    OTHER = "other"
    EXTENDED = "_extended"
