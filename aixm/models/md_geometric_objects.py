from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_geometric_objects_type import MdGeometricObjectsType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdGeometricObjects(MdGeometricObjectsType):
    class Meta:
        name = "MD_GeometricObjects"
        namespace = "http://www.isotc211.org/2005/gmd"
