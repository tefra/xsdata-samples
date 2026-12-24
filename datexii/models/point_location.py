from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.alert_cpoint import AlertCPoint
from datexii.models.extension_type import ExtensionType
from datexii.models.network_location import NetworkLocation
from datexii.models.openlr_point_location_reference import (
    OpenlrPointLocationReference,
)
from datexii.models.point_along_linear_element import PointAlongLinearElement
from datexii.models.point_by_coordinates import PointByCoordinates
from datexii.models.tpeg_point_location import TpegPointLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PointLocation(NetworkLocation):
    point_by_coordinates: PointByCoordinates | None = field(
        default=None,
        metadata={
            "name": "pointByCoordinates",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    point_along_linear_element: list[PointAlongLinearElement] = field(
        default_factory=list,
        metadata={
            "name": "pointAlongLinearElement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    alert_cpoint: list[AlertCPoint] = field(
        default_factory=list,
        metadata={
            "name": "alertCPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    tpeg_point_location: TpegPointLocation | None = field(
        default=None,
        metadata={
            "name": "tpegPointLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    openlr_point_location_reference: OpenlrPointLocationReference | None = (
        field(
            default=None,
            metadata={
                "name": "openlrPointLocationReference",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            },
        )
    )
    point_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pointLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
