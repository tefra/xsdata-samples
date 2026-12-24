from __future__ import annotations

from dataclasses import dataclass

from aixm.models.coordinates_type import CoordinatesType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Coordinates(CoordinatesType):
    class Meta:
        name = "coordinates"
        namespace = "http://www.opengis.net/gml/3.2"
