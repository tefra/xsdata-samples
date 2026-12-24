from __future__ import annotations

from dataclasses import dataclass, field

from .fare_debit_ref_structure import FareDebitRefStructure
from .name_of_class_trip_debit_ref_structure_type import (
    NameOfClassTripDebitRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TripDebitRefStructure(FareDebitRefStructure):
    name_of_ref_class: NameOfClassTripDebitRefStructureType = field(
        default=NameOfClassTripDebitRefStructureType.TRIP_DEBIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
