from __future__ import annotations

from dataclasses import dataclass, field

from .deck_entrance_ref_structure import DeckEntranceRefStructure
from .name_of_class_other_deck_entrance_ref_structure_type import (
    NameOfClassOtherDeckEntranceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OtherDeckEntranceRefStructure(DeckEntranceRefStructure):
    name_of_ref_class: NameOfClassOtherDeckEntranceRefStructureType = field(
        default=NameOfClassOtherDeckEntranceRefStructureType.OTHER_DECK_ENTRANCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
