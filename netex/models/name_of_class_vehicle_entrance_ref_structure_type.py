from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleEntranceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleEntrance.
    """

    ENTRANCE = "Entrance"
    STOP_PLACE_VEHICLE_ENTRANCE = "StopPlaceVehicleEntrance"
