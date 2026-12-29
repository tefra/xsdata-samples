from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_quay_ref_structure_type import (
    NameOfClassQuayRefStructureType,
)
from .stop_place_space_ref_structure import StopPlaceSpaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class QuayRefStructure(StopPlaceSpaceRefStructure):
    """
    Type for reference to a QUAY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            QuayRefStructure
    """

    name_of_ref_class: NameOfClassQuayRefStructureType = field(
        default=NameOfClassQuayRefStructureType.QUAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
