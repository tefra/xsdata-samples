from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareIntervalRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareInterval.
    """

    FARE_INTERVAL = "FareInterval"
    GEOGRAPHICAL_INTERVAL = "GeographicalInterval"
    TIME_INTERVAL = "TimeInterval"
