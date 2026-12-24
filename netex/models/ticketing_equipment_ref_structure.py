from __future__ import annotations

from dataclasses import dataclass, field

from .equipment_ref_structure import EquipmentRefStructure
from .name_of_class_ticketing_equipment_ref_structure_type import (
    NameOfClassTicketingEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TicketingEquipmentRefStructure(EquipmentRefStructure):
    name_of_ref_class: NameOfClassTicketingEquipmentRefStructureType = field(
        default=NameOfClassTicketingEquipmentRefStructureType.TICKETING_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
