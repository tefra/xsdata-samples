from __future__ import annotations

from dataclasses import dataclass, field

from .booking_policy_ref_structure import BookingPolicyRefStructure
from .name_of_class_reserving_ref_structure_type import (
    NameOfClassReservingRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ReservingRefStructure(BookingPolicyRefStructure):
    """
    Type for Reference to a RESERVING USAGE PARAMETER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ReservingRefStructure
    """

    name_of_ref_class: NameOfClassReservingRefStructureType = field(
        default=NameOfClassReservingRefStructureType.RESERVING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
