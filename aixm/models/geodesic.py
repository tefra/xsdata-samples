from __future__ import annotations

from dataclasses import dataclass

from aixm.models.geodesic_type import GeodesicType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Geodesic(GeodesicType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
