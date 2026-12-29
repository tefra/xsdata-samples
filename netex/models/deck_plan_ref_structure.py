from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_deck_plan_ref_structure_type import (
    NameOfClassDeckPlanRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPlanRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a DECK PLAN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DeckPlanRefStructure
    """

    name_of_ref_class: NameOfClassDeckPlanRefStructureType = field(
        default=NameOfClassDeckPlanRefStructureType.DECK_PLAN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
