from __future__ import annotations

from dataclasses import dataclass, field

from .link_in_sequence_ref_structure import LinkInSequenceRefStructure
from .name_of_class_link_in_journey_pattern_ref_structure_type import (
    NameOfClassLinkInJourneyPatternRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LinkInJourneyPatternRefStructure(LinkInSequenceRefStructure):
    """
    Type for a reference to a LINK IN JOURNEY PATTERN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            LinkInJourneyPatternRefStructure
    """

    name_of_ref_class: NameOfClassLinkInJourneyPatternRefStructureType = field(
        default=NameOfClassLinkInJourneyPatternRefStructureType.LINK_IN_JOURNEY_PATTERN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
