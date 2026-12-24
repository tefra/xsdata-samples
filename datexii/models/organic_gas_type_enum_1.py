from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


class OrganicGasTypeEnum1(StrEnum):
    ALL = "all"
    CNG = "cng"
    LNG = "lng"
    LPG = "lpg"
    BIOGAS = "biogas"
    OTHER = "other"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
