from __future__ import annotations

from dataclasses import dataclass, field

from .link_in_journey_pattern_ref_structure import (
    LinkInJourneyPatternRefStructure,
)
from .name_of_class_timing_link_in_journey_pattern_ref_structure_type import (
    NameOfClassTimingLinkInJourneyPatternRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimingLinkInJourneyPatternRefStructure(LinkInJourneyPatternRefStructure):
    """
    Type for reference to a TIMING LINK JOURNEY PATTERN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TimingLinkInJourneyPatternRefStructure
    """

    name_of_ref_class: NameOfClassTimingLinkInJourneyPatternRefStructureType = field(
        default=NameOfClassTimingLinkInJourneyPatternRefStructureType.TIMING_LINK_IN_JOURNEY_PATTERN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
