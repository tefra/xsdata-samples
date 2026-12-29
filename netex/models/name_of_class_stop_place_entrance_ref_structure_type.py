from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassStopPlaceEntranceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    StopPlaceEntrance.
    """

    ENTRANCE = "Entrance"
    STOP_PLACE_ENTRANCE = "StopPlaceEntrance"
