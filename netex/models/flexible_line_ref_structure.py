from __future__ import annotations

from dataclasses import dataclass, field

from .line_ref_structure import LineRefStructure
from .name_of_class_flexible_line_ref_structure_type import (
    NameOfClassFlexibleLineRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleLineRefStructure(LineRefStructure):
    """
    Type for a reference to a FLEXIBLE LINE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FlexibleLineRefStructure
    """

    name_of_ref_class: NameOfClassFlexibleLineRefStructureType = field(
        default=NameOfClassFlexibleLineRefStructureType.FLEXIBLE_LINE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
