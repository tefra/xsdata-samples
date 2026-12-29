from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSiteEquipmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    SiteEquipment.
    """

    SEATING_EQUIPMENT = "SeatingEquipment"
    SHELTER_EQUIPMENT = "ShelterEquipment"
    TROLLEY_STAND_EQUIPMENT = "TrolleyStandEquipment"
    WAITING_ROOM_EQUIPMENT = "WaitingRoomEquipment"
    LUGGAGE_LOCKER_EQUIPMENT = "LuggageLockerEquipment"
