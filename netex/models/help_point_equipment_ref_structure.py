from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_help_point_equipment_ref_structure_type import (
    NameOfClassHelpPointEquipmentRefStructureType,
)
from .passenger_equipment_ref_structure import PassengerEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class HelpPointEquipmentRefStructure(PassengerEquipmentRefStructure):
    """
    Type for a reference to an HELP POINT EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            HelpPointEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassHelpPointEquipmentRefStructureType = field(
        default=NameOfClassHelpPointEquipmentRefStructureType.HELP_POINT_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
