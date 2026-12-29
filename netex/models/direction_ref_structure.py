from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_direction_ref_structure_type import (
    NameOfClassDirectionRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DirectionRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a DIRECTION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DirectionRefStructure
    """

    name_of_ref_class: NameOfClassDirectionRefStructureType = field(
        default=NameOfClassDirectionRefStructureType.DIRECTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
