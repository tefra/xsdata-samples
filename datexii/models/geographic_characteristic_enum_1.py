from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class GeographicCharacteristicEnum1(StrEnum):
    AROUND_ABEND_IN_ROAD = "aroundABendInRoad"
    ON_BORDER = "onBorder"
    ON_PASS = "onPass"
    OVER_CREST_OF_HILL = "overCrestOfHill"
    EXTENDED = "_extended"
