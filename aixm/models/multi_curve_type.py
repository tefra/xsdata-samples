from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_geometric_aggregate_type import (
    AbstractGeometricAggregateType,
)
from aixm.models.curve_members import CurveMembers
from aixm.models.curve_property_type_1 import CurveMember

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MultiCurveType(AbstractGeometricAggregateType):
    curve_member: list[CurveMember] = field(
        default_factory=list,
        metadata={
            "name": "curveMember",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    curve_members: CurveMembers | None = field(
        default=None,
        metadata={
            "name": "curveMembers",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
