from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareIntervalRefStructureType(StrEnum):
    FARE_INTERVAL = "FareInterval"
    GEOGRAPHICAL_INTERVAL = "GeographicalInterval"
    TIME_INTERVAL = "TimeInterval"
