from __future__ import annotations

from dataclasses import dataclass

from aixm.models.point_property_type_1 import PointPropertyType1

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class PointRep(PointPropertyType1):
    class Meta:
        name = "pointRep"
        namespace = "http://www.opengis.net/gml/3.2"
