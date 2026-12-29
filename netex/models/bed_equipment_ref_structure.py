from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_bed_equipment_ref_structure_type import (
    NameOfClassBedEquipmentRefStructureType,
)
from .spot_equipment_ref_structure import SpotEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BedEquipmentRefStructure(SpotEquipmentRefStructure):
    """
    Type for a reference to a BED EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            BedEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassBedEquipmentRefStructureType = field(
        default=NameOfClassBedEquipmentRefStructureType.BED_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
