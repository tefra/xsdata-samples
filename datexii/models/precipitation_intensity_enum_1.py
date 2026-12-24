from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class PrecipitationIntensityEnum1(StrEnum):
    NO_PHENOMENA = "noPhenomena"
    LIGHT = "light"
    MODERATE = "moderate"
    HEAVY = "heavy"
    VIOLENT = "violent"
    SEVERE = "severe"
    EXTENDED = "_extended"
