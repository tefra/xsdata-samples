from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_parking_bay_ref_structure_type import (
    NameOfClassParkingBayRefStructureType,
)
from .site_component_ref_structure import SiteComponentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingBayRefStructure(SiteComponentRefStructure):
    """
    Type for a reference to a PARKING BAY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ParkingBayRefStructure
    """

    name_of_ref_class: NameOfClassParkingBayRefStructureType = field(
        default=NameOfClassParkingBayRefStructureType.PARKING_BAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
