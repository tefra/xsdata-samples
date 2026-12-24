from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class OctaneTypeEnum1(StrEnum):
    OCTANE95 = "octane95"
    OCTANE98 = "octane98"
    OTHER = "other"
    EXTENDED = "_extended"
