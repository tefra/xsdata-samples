from __future__ import annotations

from dataclasses import dataclass, field

from .journey_ref_structure import JourneyRefStructure
from .name_of_class_service_journey_ref_structure_type import (
    NameOfClassServiceJourneyRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceJourneyRefStructure(JourneyRefStructure):
    """
    Type for a reference to a SERVICE JOURNEY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServiceJourneyRefStructure
    """

    name_of_ref_class: NameOfClassServiceJourneyRefStructureType = field(
        default=NameOfClassServiceJourneyRefStructureType.SERVICE_JOURNEY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
