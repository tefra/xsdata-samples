from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_waiting_room_equipment_ref_structure_type import (
    NameOfClassWaitingRoomEquipmentRefStructureType,
)
from .site_equipment_ref_structure import SiteEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class WaitingRoomEquipmentRefStructure(SiteEquipmentRefStructure):
    """
    Type for a reference to an WAITING ROOM EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            WaitingRoomEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassWaitingRoomEquipmentRefStructureType = field(
        default=NameOfClassWaitingRoomEquipmentRefStructureType.WAITING_ROOM_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
