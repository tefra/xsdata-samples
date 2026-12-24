from __future__ import annotations

from dataclasses import dataclass

from aixm.models.cylinder_type import CylinderType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Cylinder(CylinderType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
