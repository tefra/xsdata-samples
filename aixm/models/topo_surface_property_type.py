from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.topo_surface import TopoSurface

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TopoSurfacePropertyType:
    topo_surface: TopoSurface = field(
        metadata={
            "name": "TopoSurface",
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
