from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFarePointInPatternRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FarePointInPattern.
    """

    FARE_POINT_IN_PATTERN = "FarePointInPattern"
