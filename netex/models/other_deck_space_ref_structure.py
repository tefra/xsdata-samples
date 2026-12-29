from __future__ import annotations

from dataclasses import dataclass, field

from .deck_space_ref_structure import DeckSpaceRefStructure
from .name_of_class_other_deck_space_ref_structure_type import (
    NameOfClassOtherDeckSpaceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OtherDeckSpaceRefStructure(DeckSpaceRefStructure):
    """
    Type for a reference to a OTHER DECK SPACE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OtherDeckSpaceRefStructure
    """

    name_of_ref_class: NameOfClassOtherDeckSpaceRefStructureType = field(
        default=NameOfClassOtherDeckSpaceRefStructureType.OTHER_DECK_SPACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
