from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_surface_type import AbstractSurfaceType
from aixm.models.patches import Patches
from aixm.models.polygon_patches import PolygonPatches
from aixm.models.triangle_patches import TrianglePatches

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class SurfaceType1(AbstractSurfaceType):
    class Meta:
        name = "SurfaceType"

    triangle_patches_or_polygon_patches_or_patches: (
        TrianglePatches | PolygonPatches | Patches | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "trianglePatches",
                    "type": TrianglePatches,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "polygonPatches",
                    "type": PolygonPatches,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "patches",
                    "type": Patches,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
