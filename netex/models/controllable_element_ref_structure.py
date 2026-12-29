from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_controllable_element_ref_structure_type import (
    NameOfClassControllableElementRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ControllableElementRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a CONTROLLABLE ELEMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ControllableElementRefStructure
    """

    name_of_ref_class: NameOfClassControllableElementRefStructureType = field(
        default=NameOfClassControllableElementRefStructureType.CONTROLLABLE_ELEMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
