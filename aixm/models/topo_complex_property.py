from __future__ import annotations

from dataclasses import dataclass

from aixm.models.topo_complex_type import TopoComplexPropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TopoComplexProperty(TopoComplexPropertyType):
    class Meta:
        name = "topoComplexProperty"
        namespace = "http://www.opengis.net/gml/3.2"
