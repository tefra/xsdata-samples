from __future__ import annotations

from dataclasses import dataclass, field

from .generic_path_link_ref_structure import GenericPathLinkRefStructure
from .name_of_class_deck_path_link_ref_structure_type import (
    NameOfClassDeckPathLinkRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPathLinkRefStructure(GenericPathLinkRefStructure):
    """
    Type for a reference to a DECK PATH LINK.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DeckPathLinkRefStructure
    """

    name_of_ref_class: NameOfClassDeckPathLinkRefStructureType = field(
        default=NameOfClassDeckPathLinkRefStructureType.DECK_PATH_LINK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
