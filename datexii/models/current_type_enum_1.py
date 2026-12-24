from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class CurrentTypeEnum1(StrEnum):
    AC = "ac"
    DC = "dc"
    EXTENDED = "_extended"
