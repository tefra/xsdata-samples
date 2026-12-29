from __future__ import annotations

from dataclasses import dataclass, field

from .booking_arrangement_ref_structure import BookingArrangementRefStructure
from .name_of_class_service_booking_arrangement_ref_structure_type import (
    NameOfClassServiceBookingArrangementRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceBookingArrangementRefStructure(BookingArrangementRefStructure):
    """
    Type for a reference to a SERVICE BOOKING ARRANGEMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServiceBookingArrangementRefStructure
    """

    name_of_ref_class: NameOfClassServiceBookingArrangementRefStructureType = field(
        default=NameOfClassServiceBookingArrangementRefStructureType.SERVICE_BOOKING_ARRANGEMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
