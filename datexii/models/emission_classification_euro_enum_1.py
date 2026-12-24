from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class EmissionClassificationEuroEnum1(StrEnum):
    EURO5 = "euro5"
    EURO5A = "euro5a"
    EURO5B = "euro5b"
    EURO6 = "euro6"
    EURO6A = "euro6a"
    EURO6B = "euro6b"
    EURO6C = "euro6c"
    EURO_V = "euroV"
    EURO_VI = "euroVI"
    OTHER = "other"
    EXTENDED = "_extended"
