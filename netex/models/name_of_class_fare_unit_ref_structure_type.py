from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareUnitRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareUnit.
    """

    FARE_UNIT = "FareUnit"
    GEOGRAPHICAL_UNIT = "GeographicalUnit"
    TIME_UNIT = "TimeUnit"
