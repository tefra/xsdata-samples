from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_rounding_ref_structure_type import (
    NameOfClassRoundingRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoundingRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a ROUNDING.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RoundingRefStructure
    """

    name_of_ref_class: NameOfClassRoundingRefStructureType = field(
        default=NameOfClassRoundingRefStructureType.ROUNDING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
