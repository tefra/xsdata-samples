from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class BioethanolTypeEnum2(StrEnum):
    SUPER_E5 = "superE5"
    SUPER_E10 = "superE10"
    E15 = "e15"
    E85 = "e85"
    E100 = "e100"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"
