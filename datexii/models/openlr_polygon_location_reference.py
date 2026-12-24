from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_area_location_reference import (
    OpenlrAreaLocationReference,
)
from datexii.models.openlr_polygon_corners import OpenlrPolygonCorners

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrPolygonLocationReference(OpenlrAreaLocationReference):
    openlr_polygon_corners: OpenlrPolygonCorners = field(
        metadata={
            "name": "openlrPolygonCorners",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_polygon_location_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrPolygonLocationReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
