from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.grid_type import GridType
from aixm.models.point_property_type_1 import PointPropertyType1
from aixm.models.vector_type import VectorType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class RectifiedGridType(GridType):
    origin: PointPropertyType1 = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    offset_vector: list[VectorType] = field(
        default_factory=list,
        metadata={
            "name": "offsetVector",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )
