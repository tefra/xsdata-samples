from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_base_point_location import OpenlrBasePointLocation
from datexii.models.point_coordinates import PointCoordinates

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrPoiWithAccessPoint(OpenlrBasePointLocation):
    openlr_coordinates: PointCoordinates = field(
        metadata={
            "name": "openlrCoordinates",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_poi_with_access_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrPoiWithAccessPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
