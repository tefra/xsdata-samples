from __future__ import annotations

from dataclasses import dataclass, field

from .fare_debit_ref_structure import FareDebitRefStructure
from .name_of_class_booking_debit_ref_structure_type import (
    NameOfClassBookingDebitRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BookingDebitRefStructure(FareDebitRefStructure):
    """
    Type for Reference to a BOOKING DEBIT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            BookingDebitRefStructure
    """

    name_of_ref_class: NameOfClassBookingDebitRefStructureType = field(
        default=NameOfClassBookingDebitRefStructureType.BOOKING_DEBIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
