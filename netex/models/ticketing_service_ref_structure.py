from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_ticketing_service_ref_structure_type import (
    NameOfClassTicketingServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TicketingServiceRefStructure(LocalServiceRefStructure):
    name_of_ref_class: NameOfClassTicketingServiceRefStructureType = field(
        default=NameOfClassTicketingServiceRefStructureType.TICKETING_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
