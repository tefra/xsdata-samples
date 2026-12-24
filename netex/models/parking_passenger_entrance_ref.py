from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_entrance_ref_structure_type import (
    NameOfClassEntranceRefStructureType,
)
from .parking_passenger_entrance_ref_structure import (
    ParkingPassengerEntranceRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingPassengerEntranceRef(ParkingPassengerEntranceRefStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    name_of_ref_class: NameOfClassEntranceRefStructureType | None = field(
        default=None,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
