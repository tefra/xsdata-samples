from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_stop_point_in_journey_pattern_ref_structure_type import (
    NameOfClassStopPointInJourneyPatternRefStructureType,
)
from .point_in_journey_pattern_ref_structure import (
    PointInJourneyPatternRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPointInJourneyPatternRefStructure(PointInJourneyPatternRefStructure):
    """
    Type for a reference to a STOP POINT IN SEQUENCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            StopPointInJourneyPatternRefStructure
    """

    name_of_ref_class: NameOfClassStopPointInJourneyPatternRefStructureType = field(
        default=NameOfClassStopPointInJourneyPatternRefStructureType.STOP_POINT_IN_JOURNEY_PATTERN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
