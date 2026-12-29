from __future__ import annotations

from dataclasses import dataclass, field

from .installed_equipment_ref_structure import InstalledEquipmentRefStructure
from .name_of_class_cycle_storage_equipment_ref_structure_type import (
    NameOfClassCycleStorageEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CycleStorageEquipmentRefStructure(InstalledEquipmentRefStructure):
    """
    Type for a reference to an CYCLE STORAGE EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CycleStorageEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassCycleStorageEquipmentRefStructureType = field(
        default=NameOfClassCycleStorageEquipmentRefStructureType.CYCLE_STORAGE_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
