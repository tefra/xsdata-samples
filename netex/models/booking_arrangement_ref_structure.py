from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_booking_arrangement_ref_structure_type import (
    NameOfClassBookingArrangementRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BookingArrangementRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a BOOKING ARRANGEMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            BookingArrangementRefStructure
    """

    name_of_ref_class: NameOfClassBookingArrangementRefStructureType = field(
        default=NameOfClassBookingArrangementRefStructureType.BOOKING_ARRANGEMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
