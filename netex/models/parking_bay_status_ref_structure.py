from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_parking_bay_status_ref_structure_type import (
    NameOfClassParkingBayStatusRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingBayStatusRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a PARKING BAY STATUS.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ParkingBayStatusRefStructure
    """

    name_of_ref_class: NameOfClassParkingBayStatusRefStructureType = field(
        default=NameOfClassParkingBayStatusRefStructureType.PARKING_BAY_STATUS,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
