from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_template_service_journey_ref_structure_type import (
    NameOfClassTemplateServiceJourneyRefStructureType,
)
from .service_journey_ref_structure import ServiceJourneyRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TemplateServiceJourneyRefStructure(ServiceJourneyRefStructure):
    """
    Type for a reference to a TEMPLATE VEHICLE JOURNEY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TemplateServiceJourneyRefStructure
    """

    name_of_ref_class: NameOfClassTemplateServiceJourneyRefStructureType = field(
        default=NameOfClassTemplateServiceJourneyRefStructureType.TEMPLATE_SERVICE_JOURNEY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
