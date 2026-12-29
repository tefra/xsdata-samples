from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_deck_entrance_usage_ref_structure_type import (
    NameOfClassTypeOfDeckEntranceUsageRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfDeckEntranceUsageRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF DECK VEHICLE ENTRANCE USAGE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfDeckEntranceUsageRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfDeckEntranceUsageRefStructureType = field(
        default=NameOfClassTypeOfDeckEntranceUsageRefStructureType.TYPE_OF_DECK_ENTRANCE_USAGE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
