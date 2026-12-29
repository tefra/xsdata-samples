from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassStopPlaceVehicleEntranceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    StopPlaceVehicleEntrance.
    """

    ENTRANCE = "Entrance"
    STOP_PLACE_VEHICLE_ENTRANCE = "StopPlaceVehicleEntrance"
