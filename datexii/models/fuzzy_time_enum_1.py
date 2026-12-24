from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


class FuzzyTimeEnum1(StrEnum):
    DAWN = "dawn"
    SUNSET = "sunset"
    EXTENDED = "_extended"
