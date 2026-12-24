from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassLocatableSpotRefStructureType(StrEnum):
    LUGGAGE_SPOT = "LuggageSpot"
    PASSENGER_SPOT = "PassengerSpot"
    PASSENGER_VEHICLE_SPOT = "PassengerVehicleSpot"
