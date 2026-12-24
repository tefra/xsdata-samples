from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class StructureTypeEnum1(StrEnum):
    ON_STREET = "onStreet"
    OFF_STREET_SURFACE = "offStreetSurface"
    OFF_STREET_STRUCTURE = "offStreetStructure"
    EXTENDED = "_extended"
