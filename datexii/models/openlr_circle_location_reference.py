from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_area_location_reference import (
    OpenlrAreaLocationReference,
)
from datexii.models.openlr_geo_coordinate import OpenlrGeoCoordinate

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrCircleLocationReference(OpenlrAreaLocationReference):
    openlr_radius: int = field(
        metadata={
            "name": "openlrRadius",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_geo_coordinate: OpenlrGeoCoordinate = field(
        metadata={
            "name": "openlrGeoCoordinate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_circle_location_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrCircleLocationReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
