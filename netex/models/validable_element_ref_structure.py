from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_validable_element_ref_structure_type import (
    NameOfClassValidableElementRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ValidableElementRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a VALIDABLE ELEMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ValidableElementRefStructure
    """

    name_of_ref_class: NameOfClassValidableElementRefStructureType = field(
        default=NameOfClassValidableElementRefStructureType.VALIDABLE_ELEMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
