from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_rubbish_disposal_equipment_ref_structure_type import (
    NameOfClassRubbishDisposalEquipmentRefStructureType,
)
from .passenger_equipment_ref_structure import PassengerEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RubbishDisposalEquipmentRefStructure(PassengerEquipmentRefStructure):
    """
    Type for a reference to an RUBBISH DISPOSAL EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RubbishDisposalEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassRubbishDisposalEquipmentRefStructureType = field(
        default=NameOfClassRubbishDisposalEquipmentRefStructureType.RUBBISH_DISPOSAL_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
