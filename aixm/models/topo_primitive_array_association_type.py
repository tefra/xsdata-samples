from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.face_or_topo_solid_property_type import (
    Edge,
    Face,
    Node,
    TopoSolid,
)

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TopoPrimitiveArrayAssociationType:
    choice: list[TopoSolid | Face | Edge | Node] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TopoSolid",
                    "type": TopoSolid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Face",
                    "type": Face,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Edge",
                    "type": Edge,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Node",
                    "type": Node,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
