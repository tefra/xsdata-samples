from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_geometric_aggregate_type import (
    AbstractGeometricAggregateType,
)
from aixm.models.surface_members import SurfaceMembers
from aixm.models.surface_property_type_1 import SurfaceMember

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MultiSurfaceType(AbstractGeometricAggregateType):
    surface_member: list[SurfaceMember] = field(
        default_factory=list,
        metadata={
            "name": "surfaceMember",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    surface_members: SurfaceMembers | None = field(
        default=None,
        metadata={
            "name": "surfaceMembers",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
