from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.cone import Cone
from aixm.models.cylinder import Cylinder
from aixm.models.polygon_patch import PolygonPatch
from aixm.models.rectangle import Rectangle
from aixm.models.sphere import Sphere
from aixm.models.triangle import Triangle

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class SurfacePatchArrayPropertyType:
    """
    gml:SurfacePatchArrayPropertyType is a container for a sequence of
    surface patches.
    """

    choice: list[
        Sphere | Cylinder | Cone | Rectangle | Triangle | PolygonPatch
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Sphere",
                    "type": Sphere,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Cylinder",
                    "type": Cylinder,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Cone",
                    "type": Cone,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Rectangle",
                    "type": Rectangle,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Triangle",
                    "type": Triangle,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "PolygonPatch",
                    "type": PolygonPatch,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
