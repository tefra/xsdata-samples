from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_topology_type import AbstractTopologyType
from aixm.models.aggregation_type import AggregationType
from aixm.models.face_or_topo_solid_property_type import DirectedEdge

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TopoCurveType(AbstractTopologyType):
    directed_edge: list[DirectedEdge] = field(
        default_factory=list,
        metadata={
            "name": "directedEdge",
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
