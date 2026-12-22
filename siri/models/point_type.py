from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_geometric_primitive_type import (
    AbstractGeometricPrimitiveType,
)
from siri.models.pos import Pos

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class PointType(AbstractGeometricPrimitiveType):
    pos: Pos | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
