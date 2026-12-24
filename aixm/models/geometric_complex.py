from __future__ import annotations

from dataclasses import dataclass

from aixm.models.geometric_complex_type import GeometricComplexType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeometricComplex(GeometricComplexType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
