from __future__ import annotations

from dataclasses import dataclass

from aixm.models.ex_bounding_polygon_type import ExBoundingPolygonType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class ExBoundingPolygon(ExBoundingPolygonType):
    class Meta:
        name = "EX_BoundingPolygon"
        namespace = "http://www.isotc211.org/2005/gmd"
