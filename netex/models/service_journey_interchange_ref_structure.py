from __future__ import annotations

from dataclasses import dataclass, field

from .interchange_ref_structure import InterchangeRefStructure
from .name_of_class_service_journey_interchange_ref_structure_type import (
    NameOfClassServiceJourneyInterchangeRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceJourneyInterchangeRefStructure(InterchangeRefStructure):
    """
    Type for a reference to a SERVICE JOURNEY INTERCHANGE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServiceJourneyInterchangeRefStructure
    """

    name_of_ref_class: NameOfClassServiceJourneyInterchangeRefStructureType = field(
        default=NameOfClassServiceJourneyInterchangeRefStructureType.SERVICE_JOURNEY_INTERCHANGE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
