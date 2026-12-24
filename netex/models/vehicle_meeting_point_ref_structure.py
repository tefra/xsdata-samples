from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_point_ref_structure_type import (
    NameOfClassPointRefStructureType,
)
from .point_ref_structure import PointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingPointRefStructure(PointRefStructure):
    name_of_ref_class: NameOfClassPointRefStructureType = field(
        default=NameOfClassPointRefStructureType.VEHICLE_MEETING_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
