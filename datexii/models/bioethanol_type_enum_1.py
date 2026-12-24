from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


class BioethanolTypeEnum1(StrEnum):
    SUPER_E5 = "superE5"
    SUPER_E10 = "superE10"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
