from __future__ import annotations

from dataclasses import dataclass, field

from .fare_element_in_sequence_ref_structure import (
    FareElementInSequenceRefStructure,
)
from .name_of_class_access_right_in_product_ref_structure_type import (
    NameOfClassAccessRightInProductRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessRightInProductRefStructure(FareElementInSequenceRefStructure):
    """
    Type for Reference to an ACCESS RIGHT IN PRODUCT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AccessRightInProductRefStructure
    """

    name_of_ref_class: NameOfClassAccessRightInProductRefStructureType = field(
        default=NameOfClassAccessRightInProductRefStructureType.ACCESS_RIGHT_IN_PRODUCT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
