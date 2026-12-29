from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassWaitingEquipmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    WaitingEquipment.
    """

    SEATING_EQUIPMENT = "SeatingEquipment"
    SHELTER_EQUIPMENT = "ShelterEquipment"
    WAITING_ROOM_EQUIPMENT = "WaitingRoomEquipment"
