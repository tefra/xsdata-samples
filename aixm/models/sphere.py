from __future__ import annotations

from dataclasses import dataclass

from aixm.models.sphere_type import SphereType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Sphere(SphereType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
