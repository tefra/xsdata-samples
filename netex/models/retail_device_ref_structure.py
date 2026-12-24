from __future__ import annotations

from dataclasses import dataclass, field

from .equipment_ref_structure import EquipmentRefStructure
from .name_of_class_retail_device_ref_structure_type import (
    NameOfClassRetailDeviceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RetailDeviceRefStructure(EquipmentRefStructure):
    name_of_ref_class: NameOfClassRetailDeviceRefStructureType = field(
        default=NameOfClassRetailDeviceRefStructureType.RETAIL_DEVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
