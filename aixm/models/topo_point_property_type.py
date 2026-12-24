from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.topo_point import TopoPoint

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TopoPointPropertyType:
    topo_point: TopoPoint = field(
        metadata={
            "name": "TopoPoint",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
