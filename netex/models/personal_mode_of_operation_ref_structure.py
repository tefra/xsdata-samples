from __future__ import annotations

from dataclasses import dataclass, field

from .mode_of_operation_ref_structure import ModeOfOperationRefStructure
from .name_of_class_personal_mode_of_operation_ref_structure_type import (
    NameOfClassPersonalModeOfOperationRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PersonalModeOfOperationRefStructure(ModeOfOperationRefStructure):
    """
    Type for a reference to a PERSONAL MODE OF OPERATION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PersonalModeOfOperationRefStructure
    """

    name_of_ref_class: NameOfClassPersonalModeOfOperationRefStructureType = field(
        default=NameOfClassPersonalModeOfOperationRefStructureType.PERSONAL_MODE_OF_OPERATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
