from __future__ import annotations

from dataclasses import dataclass

from aixm.models.topo_point_type import TopoPointType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TopoPoint(TopoPointType):
    """
    The intended use of gml:TopoPoint is to appear within a point feature
    to express the structural and possibly geometric relationships of this
    feature to other features via shared node definitions.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
