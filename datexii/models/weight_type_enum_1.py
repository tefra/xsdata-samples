from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class WeightTypeEnum1(StrEnum):
    ACTUAL = "actual"
    MAXIMUM_PERMITTED = "maximumPermitted"
    EXTENDED = "_extended"
