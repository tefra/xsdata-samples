from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.alert_cpoint import AlertCpoint
from siri.models.extension_type import ExtensionType
from siri.models.network_location import NetworkLocation
from siri.models.point_by_coordinates import PointByCoordinates
from siri.models.roadside_reference_point import RoadsideReferencePoint
from siri.models.tpeg_point_location import TpegPointLocation

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class Point1(NetworkLocation):
    class Meta:
        name = "Point"

    tpeg_point_location: TpegPointLocation | None = field(
        default=None,
        metadata={
            "name": "tpegPointLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    alert_cpoint: AlertCpoint | None = field(
        default=None,
        metadata={
            "name": "alertCPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    roadside_reference_point: RoadsideReferencePoint | None = field(
        default=None,
        metadata={
            "name": "roadsideReferencePoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    point_by_coordinates: PointByCoordinates | None = field(
        default=None,
        metadata={
            "name": "pointByCoordinates",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "pointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
