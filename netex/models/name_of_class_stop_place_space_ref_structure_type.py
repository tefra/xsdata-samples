from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassStopPlaceSpaceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    StopPlaceSpace.
    """

    ACCESS_SPACE = "AccessSpace"
    BOARDING_POSITION = "BoardingPosition"
    QUAY = "Quay"
    TAXI_STAND = "TaxiStand"
    VEHICLE_STOPPING_PLACE = "VehicleStoppingPlace"
    VEHICLE_STOPPING_POSITION = "VehicleStoppingPosition"
