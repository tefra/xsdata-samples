from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassDeckEntranceRefStructureType(StrEnum):
    DECK_VEHICLE_ENTRANCE = "DeckVehicleEntrance"
    OTHER_DECK_ENTRANCE = "OtherDeckEntrance"
    PASSENGER_ENTRANCE = "PassengerEntrance"
