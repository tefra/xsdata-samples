from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_parking_capacity_ref_structure_type import (
    NameOfClassParkingCapacityRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingCapacityRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a PARKING CAPACITY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ParkingCapacityRefStructure
    """

    name_of_ref_class: NameOfClassParkingCapacityRefStructureType = field(
        default=NameOfClassParkingCapacityRefStructureType.PARKING_CAPACITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
