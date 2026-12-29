from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_flexible_quay_ref_structure_type import (
    NameOfClassFlexibleQuayRefStructureType,
)
from .place_ref_structure import PlaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleQuayRefStructure(PlaceRefStructure):
    """
    Type for reference to a FLEXIBLE QUAY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FlexibleQuayRefStructure
    """

    name_of_ref_class: NameOfClassFlexibleQuayRefStructureType = field(
        default=NameOfClassFlexibleQuayRefStructureType.FLEXIBLE_QUAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
