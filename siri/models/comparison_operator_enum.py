from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


class ComparisonOperatorEnum(StrEnum):
    EQUAL_TO = "equalTo"
    GREATER_THAN = "greaterThan"
    GREATHER_THAN_OR_EQUAL_TO = "greatherThanOrEqualTo"
    LESS_THAN = "lessThan"
    LESS_THAN_OR_EQUAL_TO = "lessThanOrEqualTo"
