from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.topo_volume import TopoVolume

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TopoVolumePropertyType:
    topo_volume: TopoVolume = field(
        metadata={
            "name": "TopoVolume",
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
