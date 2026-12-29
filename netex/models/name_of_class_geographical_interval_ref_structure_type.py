from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassGeographicalIntervalRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    GeographicalInterval.
    """

    GEOGRAPHICAL_INTERVAL = "GeographicalInterval"
