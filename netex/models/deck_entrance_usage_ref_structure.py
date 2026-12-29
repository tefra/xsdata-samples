from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_deck_entrance_usage_ref_structure_type import (
    NameOfClassDeckEntranceUsageRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceUsageRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a DECK ENTRANCE USAGE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DeckEntranceUsageRefStructure
    """

    name_of_ref_class: NameOfClassDeckEntranceUsageRefStructureType = field(
        default=NameOfClassDeckEntranceUsageRefStructureType.DECK_ENTRANCE_USAGE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
