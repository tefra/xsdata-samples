from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_geometry_type import AbstractGeometryType
from aixm.models.aggregation_type import AggregationType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractGeometricAggregateType(AbstractGeometryType):
    aggregation_type: AggregationType | None = field(
        default=None,
        metadata={
            "name": "aggregationType",
            "type": "Attribute",
        },
    )
