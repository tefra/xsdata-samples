from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_point_in_pattern_ref_structure_type import (
    NameOfClassFarePointInPatternRefStructureType,
)
from .point_in_journey_pattern_ref_structure import (
    PointInJourneyPatternRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FarePointInPatternRefStructure(PointInJourneyPatternRefStructure):
    """
    Type for Reference to a FARE POINT IN JOURNEY PATTERN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FarePointInPatternRefStructure
    """

    name_of_ref_class: NameOfClassFarePointInPatternRefStructureType = field(
        default=NameOfClassFarePointInPatternRefStructureType.FARE_POINT_IN_PATTERN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
