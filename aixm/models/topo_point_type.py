from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_topology_type import AbstractTopologyType
from aixm.models.face_or_topo_solid_property_type import DirectedNode

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TopoPointType(AbstractTopologyType):
    directed_node: DirectedNode = field(
        metadata={
            "name": "directedNode",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
