from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_plug_ref_structure_type import (
    NameOfClassTypeOfPlugRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfPlugRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF PLUG.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfPlugRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfPlugRefStructureType = field(
        default=NameOfClassTypeOfPlugRefStructureType.TYPE_OF_PLUG,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
