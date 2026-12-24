from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_geometry_type import AbstractGeometryType
from aixm.models.aggregation_type import AggregationType
from aixm.models.geometric_primitive_property_type import (
    GeometricPrimitivePropertyType,
)

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeometricComplexType(AbstractGeometryType):
    element: list[GeometricPrimitivePropertyType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )
    aggregation_type: AggregationType | None = field(
        default=None,
        metadata={
            "name": "aggregationType",
            "type": "Attribute",
        },
    )
