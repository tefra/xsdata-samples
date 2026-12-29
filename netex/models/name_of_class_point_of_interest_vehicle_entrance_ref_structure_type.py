from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPointOfInterestVehicleEntranceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    PointOfInterestVehicleEntrance.
    """

    ENTRANCE = "Entrance"
    POINT_OF_INTEREST_VEHICLE_ENTRANCE = "PointOfInterestVehicleEntrance"
