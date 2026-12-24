from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_infrastructure_point_ref_structure_type import (
    NameOfClassInfrastructurePointRefStructureType,
)
from .point_ref_structure import PointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class InfrastructurePointRefStructure(PointRefStructure):
    name_of_ref_class: (
        NameOfClassInfrastructurePointRefStructureType | None
    ) = field(
        default=None,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
