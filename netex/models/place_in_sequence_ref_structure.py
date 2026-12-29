from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_place_in_sequence_ref_structure_type import (
    NameOfClassPlaceInSequenceRefStructureType,
)
from .point_in_sequence_ref_structure import PointInSequenceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PlaceInSequenceRefStructure(PointInSequenceRefStructure):
    """
    Type for reference to a PLACE IN SEQUENCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PlaceInSequenceRefStructure
    """

    name_of_ref_class: NameOfClassPlaceInSequenceRefStructureType = field(
        default=NameOfClassPlaceInSequenceRefStructureType.PLACE_IN_SEQUENCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
