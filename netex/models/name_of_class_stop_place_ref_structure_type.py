from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassStopPlaceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    StopPlace.
    """

    STOP_PLACE = "StopPlace"
    TAXI_RANK = "TaxiRank"
