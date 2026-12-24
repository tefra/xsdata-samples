from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


class ConditionOperator2(StrEnum):
    OR = "or"
    XOR = "xor"
    AND = "and"
    EXTENDED = "_extended"
