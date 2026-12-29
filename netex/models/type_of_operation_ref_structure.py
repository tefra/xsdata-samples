from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_operation_ref_structure_type import (
    NameOfClassTypeOfOperationRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfOperationRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to aTYPE OF OPERATION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfOperationRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfOperationRefStructureType = field(
        default=NameOfClassTypeOfOperationRefStructureType.TYPE_OF_OPERATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
