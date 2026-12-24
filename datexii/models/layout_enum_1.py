from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class LayoutEnum1(StrEnum):
    LAY_BY = "layBy"
    OPEN_SPACE = "openSpace"
    NESTED = "nested"
    FIELD = "field"
    BUILDING = "building"
    EXTENDED = "_extended"
