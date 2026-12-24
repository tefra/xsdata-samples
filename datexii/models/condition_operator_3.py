from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


class ConditionOperator3(StrEnum):
    AND = "and"
    OR = "or"
    XOR = "xor"
    EXTENDED = "_extended"
