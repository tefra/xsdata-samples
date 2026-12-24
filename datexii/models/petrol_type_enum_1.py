from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


class PetrolTypeEnum1(StrEnum):
    ALL = "all"
    OCTANE95 = "octane95"
    OCTANE98 = "octane98"
    LEADED = "leaded"
    UNLEADED = "unleaded"
    SUPER_E5 = "superE5"
    SUPER_E10 = "superE10"
    OTHER = "other"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
