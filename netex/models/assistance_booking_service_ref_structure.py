from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_assistance_booking_service_ref_structure_type import (
    NameOfClassAssistanceBookingServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AssistanceBookingServiceRefStructure(LocalServiceRefStructure):
    """
    Type for a reference to an ASSISTANCE BOOKING SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AssistanceBookingServiceRefStructure
    """

    name_of_ref_class: NameOfClassAssistanceBookingServiceRefStructureType = field(
        default=NameOfClassAssistanceBookingServiceRefStructureType.ASSISTANCE_BOOKING_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
