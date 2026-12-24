from __future__ import annotations

from dataclasses import dataclass, field

from .deck_component_ref_structure import DeckComponentRefStructure
from .name_of_class_deck_window_ref_structure_type import (
    NameOfClassDeckWindowRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckWindowRefStructure(DeckComponentRefStructure):
    name_of_ref_class: NameOfClassDeckWindowRefStructureType = field(
        default=NameOfClassDeckWindowRefStructureType.DECK_WINDOW,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
