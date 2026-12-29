from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_driver_permit_ref_structure_type import (
    NameOfClassTypeOfDriverPermitRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfDriverPermitRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF DRIVER PERMIT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfDriverPermitRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfDriverPermitRefStructureType = field(
        default=NameOfClassTypeOfDriverPermitRefStructureType.TYPE_OF_DRIVER_PERMIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
