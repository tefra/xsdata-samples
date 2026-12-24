from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.point_coordinates import PointCoordinates

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrPolygonCorners:
    openlr_coordinates: list[PointCoordinates] = field(
        default_factory=list,
        metadata={
            "name": "openlrCoordinates",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "min_occurs": 3,
        },
    )
    openlr_polygon_corners_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrPolygonCornersExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
