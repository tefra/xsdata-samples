from __future__ import annotations

from dataclasses import dataclass

from aixm.models.surface_type_1 import SurfaceType1

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TriangulatedSurface(SurfaceType1):
    """
    A triangulated surface is a polyhedral surface that is composed only of
    triangles.

    There is no restriction on how the triangulation is derived.
    trianglePatches encapsulates the triangles of the triangulated surface.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
