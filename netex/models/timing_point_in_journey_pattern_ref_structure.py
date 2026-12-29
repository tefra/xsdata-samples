from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_timing_point_in_journey_pattern_ref_structure_type import (
    NameOfClassTimingPointInJourneyPatternRefStructureType,
)
from .point_in_journey_pattern_ref_structure import (
    PointInJourneyPatternRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimingPointInJourneyPatternRefStructure(
    PointInJourneyPatternRefStructure
):
    """
    Type for reference to a TIMING POINT JOURNEY PATTERN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TimingPointInJourneyPatternRefStructure
    """

    name_of_ref_class: NameOfClassTimingPointInJourneyPatternRefStructureType = field(
        default=NameOfClassTimingPointInJourneyPatternRefStructureType.TIMING_POINT_IN_JOURNEY_PATTERN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
