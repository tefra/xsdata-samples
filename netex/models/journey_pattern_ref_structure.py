from __future__ import annotations

from dataclasses import dataclass, field

from .link_sequence_ref_structure import LinkSequenceRefStructure
from .name_of_class_journey_pattern_ref_structure_type import (
    NameOfClassJourneyPatternRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPatternRefStructure(LinkSequenceRefStructure):
    """
    Type for a reference to a JOURNEY PATTERN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            JourneyPatternRefStructure
    """

    name_of_ref_class: NameOfClassJourneyPatternRefStructureType = field(
        default=NameOfClassJourneyPatternRefStructureType.JOURNEY_PATTERN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
