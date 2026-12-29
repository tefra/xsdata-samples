from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_flexible_service_ref_structure_type import (
    NameOfClassTypeOfFlexibleServiceRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFlexibleServiceRefStructure(TypeOfValueRefStructure):
    """
    Type for a TYPE OF FLEXIBLE SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfFlexibleServiceRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfFlexibleServiceRefStructureType = field(
        default=NameOfClassTypeOfFlexibleServiceRefStructureType.TYPE_OF_FLEXIBLE_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
