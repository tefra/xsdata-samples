from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class CalculationTypeEnum1(StrEnum):
    COUNTED = "counted"
    DERIVED = "derived"
    EXPECTED = "expected"
    VERIFIED = "verified"
    EXTENDED = "_extended"
