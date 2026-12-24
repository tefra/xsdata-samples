from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class GasConnectorTypeEnum1(StrEnum):
    GASEOUS_HYDROGEN = "gaseousHydrogen"
    LIQUID_HYDROGEN = "liquidHydrogen"
    CNG = "cng"
    LNG = "lng"
    LPG = "lpg"
    BIOGAS = "biogas"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
