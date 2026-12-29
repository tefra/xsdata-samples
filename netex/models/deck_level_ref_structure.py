from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_deck_level_ref_structure_type import (
    NameOfClassDeckLevelRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckLevelRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a DECK LEVEL.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DeckLevelRefStructure
    """

    name_of_ref_class: NameOfClassDeckLevelRefStructureType = field(
        default=NameOfClassDeckLevelRefStructureType.DECK_LEVEL,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
