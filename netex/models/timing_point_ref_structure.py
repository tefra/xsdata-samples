from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_timing_point_ref_structure_type import (
    NameOfClassTimingPointRefStructureType,
)
from .route_point_ref_structure import RoutePointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimingPointRefStructure(RoutePointRefStructure):
    name_of_ref_class: NameOfClassTimingPointRefStructureType = field(
        default=NameOfClassTimingPointRefStructureType.TIMING_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
