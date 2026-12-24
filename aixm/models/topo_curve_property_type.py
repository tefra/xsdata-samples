from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.topo_curve import TopoCurve

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TopoCurvePropertyType:
    topo_curve: TopoCurve = field(
        metadata={
            "name": "TopoCurve",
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
