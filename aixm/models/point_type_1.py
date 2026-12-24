from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_geometric_primitive_type import (
    AbstractGeometricPrimitiveType,
)
from aixm.models.coordinates import Coordinates
from aixm.models.pos import Pos

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class PointType1(AbstractGeometricPrimitiveType):
    class Meta:
        name = "PointType"

    pos_or_coordinates: Pos | Coordinates | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "pos",
                    "type": Pos,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "coordinates",
                    "type": Coordinates,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
