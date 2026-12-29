from __future__ import annotations

from dataclasses import dataclass, field

from .equipment_ref_structure import EquipmentRefStructure
from .name_of_class_ticketing_equipment_ref_structure_type import (
    NameOfClassTicketingEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TicketingEquipmentRefStructure(EquipmentRefStructure):
    """
    Type for a reference to a TICKETING EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TicketingEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassTicketingEquipmentRefStructureType = field(
        default=NameOfClassTicketingEquipmentRefStructureType.TICKETING_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
