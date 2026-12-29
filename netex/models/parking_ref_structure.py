from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_parking_ref_structure_type import (
    NameOfClassParkingRefStructureType,
)
from .site_ref_structure import SiteRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingRefStructure(SiteRefStructure):
    """
    Type for a reference to a PARKING.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ParkingRefStructure
    """

    name_of_ref_class: NameOfClassParkingRefStructureType = field(
        default=NameOfClassParkingRefStructureType.PARKING,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
