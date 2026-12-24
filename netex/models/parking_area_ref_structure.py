from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_parking_area_ref_structure_type import (
    NameOfClassParkingAreaRefStructureType,
)
from .site_component_ref_structure import SiteComponentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingAreaRefStructure(SiteComponentRefStructure):
    name_of_ref_class: NameOfClassParkingAreaRefStructureType = field(
        default=NameOfClassParkingAreaRefStructureType.PARKING_AREA,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
