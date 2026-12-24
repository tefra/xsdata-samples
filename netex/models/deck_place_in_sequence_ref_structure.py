from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_deck_place_in_sequence_ref_structure_type import (
    NameOfClassDeckPlaceInSequenceRefStructureType,
)
from .point_in_sequence_ref_structure import PointInSequenceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPlaceInSequenceRefStructure(PointInSequenceRefStructure):
    name_of_ref_class: NameOfClassDeckPlaceInSequenceRefStructureType = field(
        default=NameOfClassDeckPlaceInSequenceRefStructureType.DECK_PLACE_IN_SEQUENCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
