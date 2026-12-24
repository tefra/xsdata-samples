from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_deck_entrance_couple_ref_structure_type import (
    NameOfClassDeckEntranceCoupleRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceCoupleRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassDeckEntranceCoupleRefStructureType = field(
        default=NameOfClassDeckEntranceCoupleRefStructureType.DECK_ENTRANCE_COUPLE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
