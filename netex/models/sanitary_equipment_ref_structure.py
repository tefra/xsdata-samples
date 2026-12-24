from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_sanitary_equipment_ref_structure_type import (
    NameOfClassSanitaryEquipmentRefStructureType,
)
from .passenger_equipment_ref_structure import PassengerEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SanitaryEquipmentRefStructure(PassengerEquipmentRefStructure):
    name_of_ref_class: NameOfClassSanitaryEquipmentRefStructureType = field(
        default=NameOfClassSanitaryEquipmentRefStructureType.SANITARY_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
