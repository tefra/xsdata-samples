from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_point_in_journey_pattern_ref_structure_type import (
    NameOfClassPointInJourneyPatternRefStructureType,
)
from .point_in_journey_pattern_ref_structure import (
    PointInJourneyPatternRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointInSingleJourneyPathRefStructure(PointInJourneyPatternRefStructure):
    """
    Type for a reference to a POINT IN SINGLE JOURNEY PATH.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: (
        NameOfClassPointInJourneyPatternRefStructureType | None
    ) = field(
        default=None,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
