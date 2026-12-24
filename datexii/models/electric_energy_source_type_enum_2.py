from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class ElectricEnergySourceTypeEnum2(StrEnum):
    BIOGAS = "biogas"
    COAL = "coal"
    GAS = "gas"
    NUCLEAR = "nuclear"
    SOLAR = "solar"
    WATER = "water"
    WIND = "wind"
    GENERAL_GREEN = "generalGreen"
    GENERAL_FOSSIL = "generalFossil"
    OTHER = "other"
    EXTENDED = "_extended"
