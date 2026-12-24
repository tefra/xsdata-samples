from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_geometric_aggregate_type import (
    AbstractGeometricAggregateType,
)
from aixm.models.point_member import PointMember
from aixm.models.point_members import PointMembers

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MultiPointType(AbstractGeometricAggregateType):
    point_member: list[PointMember] = field(
        default_factory=list,
        metadata={
            "name": "pointMember",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    point_members: PointMembers | None = field(
        default=None,
        metadata={
            "name": "pointMembers",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
