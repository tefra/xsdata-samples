from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSectionRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Section.
    """

    COMMON_SECTION = "CommonSection"
    FARE_SECTION = "FareSection"
    GENERAL_SECTION = "GeneralSection"
    LINE_SECTION = "LineSection"
