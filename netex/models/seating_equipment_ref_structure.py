from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_seating_equipment_ref_structure_type import (
    NameOfClassSeatingEquipmentRefStructureType,
)
from .site_equipment_ref_structure import SiteEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SeatingEquipmentRefStructure(SiteEquipmentRefStructure):
    """
    Type for a reference to an SEATING EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SeatingEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassSeatingEquipmentRefStructureType = field(
        default=NameOfClassSeatingEquipmentRefStructureType.SEATING_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
