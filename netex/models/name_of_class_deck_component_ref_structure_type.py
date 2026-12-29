from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassDeckComponentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    DeckComponent.
    """

    DECK_VEHICLE_ENTRANCE = "DeckVehicleEntrance"
    DECK_WINDOW = "DeckWindow"
    OTHER_DECK_ENTRANCE = "OtherDeckEntrance"
    OTHER_DECK_SPACE = "OtherDeckSpace"
    PASSENGER_ENTRANCE = "PassengerEntrance"
    PASSENGER_SPACE = "PassengerSpace"
