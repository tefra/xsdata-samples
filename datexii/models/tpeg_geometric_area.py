from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.point_coordinates import PointCoordinates
from datexii.models.tpeg_area_descriptor import TpegAreaDescriptor
from datexii.models.tpeg_area_location import TpegAreaLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegGeometricArea(TpegAreaLocation):
    radius: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    centre_point: PointCoordinates = field(
        metadata={
            "name": "centrePoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    name: TpegAreaDescriptor | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    tpeg_geometric_area_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tpegGeometricAreaExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
