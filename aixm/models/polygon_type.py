from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_surface_type import AbstractSurfaceType
from aixm.models.exterior import Exterior
from aixm.models.interior import Interior

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class PolygonType(AbstractSurfaceType):
    exterior: Exterior | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    interior: list[Interior] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
