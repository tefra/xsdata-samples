from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_journey_pattern_ref_structure_type import (
    NameOfClassTypeOfJourneyPatternRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfJourneyPatternRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF JOURNEY PATTERN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfJourneyPatternRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfJourneyPatternRefStructureType = field(
        default=NameOfClassTypeOfJourneyPatternRefStructureType.TYPE_OF_JOURNEY_PATTERN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
