from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_activation_ref_structure_type import (
    NameOfClassTypeOfActivationRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfActivationRefStructure(TypeOfValueRefStructure):
    name_of_ref_class: NameOfClassTypeOfActivationRefStructureType = field(
        default=NameOfClassTypeOfActivationRefStructureType.TYPE_OF_ACTIVATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
