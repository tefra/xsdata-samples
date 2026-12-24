from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_point_location_reference import (
    OpenlrPointLocationReference,
)
from datexii.models.point_coordinates import PointCoordinates

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrGeoCoordinate(OpenlrPointLocationReference):
    openlr_coordinates: PointCoordinates = field(
        metadata={
            "name": "openlrCoordinates",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_geo_coordinate_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrGeoCoordinateExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
