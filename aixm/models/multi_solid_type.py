from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_geometric_aggregate_type import (
    AbstractGeometricAggregateType,
)
from aixm.models.solid_members import SolidMembers
from aixm.models.solid_property_type import SolidMember

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MultiSolidType(AbstractGeometricAggregateType):
    solid_member: list[SolidMember] = field(
        default_factory=list,
        metadata={
            "name": "solidMember",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    solid_members: SolidMembers | None = field(
        default=None,
        metadata={
            "name": "solidMembers",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
