from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class RateLineTypeEnum2(StrEnum):
    FLAT_RATE = "flatRate"
    INCREMENTING_RATE = "incrementingRate"
    FLAT_RATE_TIER = "flatRateTier"
    PER_UNIT = "perUnit"
    EXTENDED = "_extended"
