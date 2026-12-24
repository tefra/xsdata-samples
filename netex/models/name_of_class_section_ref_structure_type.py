from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSectionRefStructureType(StrEnum):
    COMMON_SECTION = "CommonSection"
    FARE_SECTION = "FareSection"
    GENERAL_SECTION = "GeneralSection"
    LINE_SECTION = "LineSection"
