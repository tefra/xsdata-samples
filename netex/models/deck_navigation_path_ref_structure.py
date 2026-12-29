from __future__ import annotations

from dataclasses import dataclass, field

from .generic_navigation_path_ref_structure import (
    GenericNavigationPathRefStructure,
)
from .name_of_class_deck_navigation_path_ref_structure_type import (
    NameOfClassDeckNavigationPathRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckNavigationPathRefStructure(GenericNavigationPathRefStructure):
    """
    Type for reference to a DECK NAVIGATION PATH.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DeckNavigationPathRefStructure
    """

    name_of_ref_class: NameOfClassDeckNavigationPathRefStructureType = field(
        default=NameOfClassDeckNavigationPathRefStructureType.DECK_NAVIGATION_PATH,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
