from __future__ import annotations

from dataclasses import dataclass

from aixm.models.geodesic_string_type import GeodesicStringType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeodesicType(GeodesicStringType):
    pass
