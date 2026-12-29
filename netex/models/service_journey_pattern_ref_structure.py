from __future__ import annotations

from dataclasses import dataclass, field

from .journey_pattern_ref_structure import JourneyPatternRefStructure
from .name_of_class_service_journey_pattern_ref_structure_type import (
    NameOfClassServiceJourneyPatternRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceJourneyPatternRefStructure(JourneyPatternRefStructure):
    """
    Type for a reference to a SERVICE JOURNEY PATTERN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServiceJourneyPatternRefStructure
    """

    name_of_ref_class: NameOfClassServiceJourneyPatternRefStructureType = field(
        default=NameOfClassServiceJourneyPatternRefStructureType.SERVICE_JOURNEY_PATTERN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
