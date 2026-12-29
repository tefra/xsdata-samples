from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassLocatableSpotRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    LocatableSpot.
    """

    LUGGAGE_SPOT = "LuggageSpot"
    PASSENGER_SPOT = "PassengerSpot"
    PASSENGER_VEHICLE_SPOT = "PassengerVehicleSpot"
