from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassOnboardSpaceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    OnboardSpace.
    """

    DECK_VEHICLE_ENTRANCE = "DeckVehicleEntrance"
    DECK_WINDOW = "DeckWindow"
    LUGGAGE_SPOT = "LuggageSpot"
    OTHER_DECK_ENTRANCE = "OtherDeckEntrance"
    OTHER_DECK_SPACE = "OtherDeckSpace"
    PASSENGER_ENTRANCE = "PassengerEntrance"
    PASSENGER_SPACE = "PassengerSpace"
    PASSENGER_SPOT = "PassengerSpot"
    PASSENGER_VEHICLE_SPOT = "PassengerVehicleSpot"
