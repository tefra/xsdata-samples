from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class LowEmissionLevelEnum1(StrEnum):
    LOW_LEVEL_EMISSION = "lowLevelEmission"
    FREE_OF_EMISSION = "freeOfEmission"
    EXTENDED = "_extended"
