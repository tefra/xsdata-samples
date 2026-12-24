from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_point_projection_ref_structure_type import (
    NameOfClassPointProjectionRefStructureType,
)
from .projection_ref_structure import ProjectionRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointProjectionRefStructure(ProjectionRefStructure):
    name_of_ref_class: NameOfClassPointProjectionRefStructureType = field(
        default=NameOfClassPointProjectionRefStructureType.POINT_PROJECTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
