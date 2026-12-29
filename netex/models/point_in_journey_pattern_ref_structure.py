from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_point_in_journey_pattern_ref_structure_type import (
    NameOfClassPointInJourneyPatternRefStructureType,
)
from .point_in_sequence_ref_structure import PointInSequenceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointInJourneyPatternRefStructure(PointInSequenceRefStructure):
    """
    Type for a reference to a POINT IN JOURNEY PATTERN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PointInJourneyPatternRefStructure
    """

    name_of_ref_class: NameOfClassPointInJourneyPatternRefStructureType = field(
        default=NameOfClassPointInJourneyPatternRefStructureType.POINT_IN_JOURNEY_PATTERN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
