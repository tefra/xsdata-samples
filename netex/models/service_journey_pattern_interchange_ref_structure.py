from __future__ import annotations

from dataclasses import dataclass, field

from .interchange_ref_structure import InterchangeRefStructure
from .name_of_class_service_journey_pattern_interchange_ref_structure_type import (
    NameOfClassServiceJourneyPatternInterchangeRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceJourneyPatternInterchangeRefStructure(InterchangeRefStructure):
    """
    Type for a reference to a SERVICE JOURNEY PATTERN INTERCHANGE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServiceJourneyPatternInterchangeRefStructure
    """

    name_of_ref_class: NameOfClassServiceJourneyPatternInterchangeRefStructureType = field(
        default=NameOfClassServiceJourneyPatternInterchangeRefStructureType.SERVICE_JOURNEY_PATTERN_INTERCHANGE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
