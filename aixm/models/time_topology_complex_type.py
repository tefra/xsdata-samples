from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_time_complex_type import AbstractTimeComplexType
from aixm.models.time_topology_primitive_property_type import (
    TimeTopologyPrimitivePropertyType,
)

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TimeTopologyComplexType(AbstractTimeComplexType):
    primitive: list[TimeTopologyPrimitivePropertyType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )
