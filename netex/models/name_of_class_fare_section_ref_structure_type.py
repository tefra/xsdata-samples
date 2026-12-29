from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareSectionRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareSection.
    """

    FARE_SECTION = "FareSection"
