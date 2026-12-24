from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_traffic_control_point_ref_structure_type import (
    NameOfClassTrafficControlPointRefStructureType,
)
from .point_ref_structure import PointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrafficControlPointRefStructure(PointRefStructure):
    name_of_ref_class: NameOfClassTrafficControlPointRefStructureType = field(
        default=NameOfClassTrafficControlPointRefStructureType.TRAFFIC_CONTROL_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
