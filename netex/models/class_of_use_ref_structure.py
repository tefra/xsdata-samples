from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_class_of_use_ref_structure_type import (
    NameOfClassClassOfUseRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ClassOfUseRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a CLASS OF USE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ClassOfUseRefStructure
    """

    name_of_ref_class: NameOfClassClassOfUseRefStructureType = field(
        default=NameOfClassClassOfUseRefStructureType.CLASS_OF_USE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
