from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_purpose_of_equipment_profile_ref_structure_type import (
    NameOfClassPurposeOfEquipmentProfileRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PurposeOfEquipmentProfileRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a PURPOSE OF EQUIPMENT PROFILE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PurposeOfEquipmentProfileRefStructure
    """

    name_of_ref_class: NameOfClassPurposeOfEquipmentProfileRefStructureType = field(
        default=NameOfClassPurposeOfEquipmentProfileRefStructureType.PURPOSE_OF_EQUIPMENT_PROFILE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
