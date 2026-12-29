from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_parking_point_ref_structure_type import (
    NameOfClassParkingPointRefStructureType,
)
from .relief_point_ref_structure import ReliefPointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingPointRefStructure(ReliefPointRefStructure):
    """
    Type for a reference to a PARKING POINT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ParkingPointRefStructure
    """

    name_of_ref_class: NameOfClassParkingPointRefStructureType = field(
        default=NameOfClassParkingPointRefStructureType.PARKING_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
