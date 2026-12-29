from __future__ import annotations

from dataclasses import dataclass, field

from .installed_equipment_ref_structure import InstalledEquipmentRefStructure
from .name_of_class_spot_equipment_ref_structure_type import (
    NameOfClassSpotEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotEquipmentRefStructure(InstalledEquipmentRefStructure):
    """
    Type for a reference to a SPOT EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SpotEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassSpotEquipmentRefStructureType = field(
        default=NameOfClassSpotEquipmentRefStructureType.SPOT_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
