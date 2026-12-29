from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_service_ref_structure_type import (
    NameOfClassTypeOfServiceRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfServiceRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfServiceRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfServiceRefStructureType = field(
        default=NameOfClassTypeOfServiceRefStructureType.TYPE_OF_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
